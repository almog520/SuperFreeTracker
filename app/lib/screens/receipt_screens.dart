import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../data/receipts.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/account.dart';
import '../state/app_state.dart';
import '../state/receipts.dart';
import '../widgets/async_view.dart';
import 'home_shell.dart';
import 'product_screen.dart';

bool _he(BuildContext context) => Localizations.localeOf(context).languageCode == 'he';

String _chain(BuildContext context, String? he, String? en) =>
    (_he(context) ? he : en)?.trim() ?? '';

String _kg(double kg) => kg.toStringAsFixed(3).replaceFirst(RegExp(r'\.?0+$'), '');

/// The line's name: the product, else the code the receipt printed.
String lineName(BuildContext context, ReceiptLine line) {
  final l = L10n.of(context);
  if (line.isDiscount) return l.discount;
  final n = line.name?.trim();
  if (n != null && n.isNotEmpty) return n;
  final c = line.code;
  return c == null || c.isEmpty ? l.unknownItemNoCode : l.unknownItem(isolate(c));
}

/// The Scan tab in receipt mode: sign in, or take/pick a photo; and the saved receipts.
class ReceiptPanel extends StatelessWidget {
  const ReceiptPanel({super.key});

  Future<void> _scan(BuildContext context, PhotoFrom from) async {
    final tools = context.read<ReceiptTools>();
    List<String> paths;
    try {
      paths = await tools.photos.get(from);
    } catch (_) {
      if (context.mounted) {
        ScaffoldMessenger.of(context)
            .showSnackBar(SnackBar(content: Text(L10n.of(context).photoFailed)));
      }
      return;
    }
    if (paths.isEmpty || !context.mounted) return;
    await Navigator.of(context)
        .push(MaterialPageRoute(builder: (_) => ReceiptReviewScreen(imagePaths: paths)));
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final tools = context.read<ReceiptTools>();
    final account = context.watch<Account>();
    final children = <Widget>[
      AppCard(
        child: Row(
          children: [
            Icon(Icons.receipt_long, size: 32, color: context.colors.primary),
            const SizedBox(width: Space.md),
            Expanded(child: Text(l.receiptIntro, style: context.text.bodyLarge)),
          ],
        ),
      ),
      const SizedBox(height: Space.lg),
    ];
    if (tools.api == null || account.status == AccountStatus.unavailable) {
      children.add(_Note(icon: Icons.cloud_off_outlined, text: l.receiptDemo));
    } else if (!account.signedIn) {
      children.addAll([
        Text(l.receiptSignInTitle, style: context.text.titleMedium),
        const SizedBox(height: Space.xs),
        Text(l.receiptSignInBody, style: context.text.bodyMedium),
        const SizedBox(height: Space.lg),
        PrimaryButton(
          key: const Key('receipt-sign-in'),
          label: l.signIn,
          icon: Icons.login,
          onPressed: () => context.read<TabIndex?>()?.value = TabIndex.settings,
        ),
      ]);
    } else {
      children.addAll([
        PrimaryButton(
          key: const Key('receipt-camera'),
          label: l.takePhoto,
          icon: Icons.photo_camera_outlined,
          onPressed: () => _scan(context, PhotoFrom.camera),
        ),
        const SizedBox(height: Space.md),
        SecondaryButton(
          key: const Key('receipt-scan'),
          label: l.scanDocument,
          icon: Icons.document_scanner_outlined,
          onPressed: () => _scan(context, PhotoFrom.scanner),
        ),
        const SizedBox(height: Space.md),
        SecondaryButton(
          key: const Key('receipt-gallery'),
          label: l.chooseFromGallery,
          icon: Icons.photo_library_outlined,
          onPressed: () => _scan(context, PhotoFrom.gallery),
        ),
        const SizedBox(height: Space.lg),
        _Note(icon: Icons.lightbulb_outline, text: l.receiptTips),
        const SizedBox(height: Space.sm),
        _Note(icon: Icons.lock_outline, text: l.receiptPrivacy),
        const SizedBox(height: Space.lg),
        AppCard(
          key: const Key('my-receipts'),
          onTap: () =>
              Navigator.of(context)
                  .push(MaterialPageRoute(builder: (_) => const MyReceiptsScreen())),
          child: Row(
            children: [
              Icon(Icons.history, color: context.colors.primary),
              const SizedBox(width: Space.md),
              Expanded(child: Text(l.myReceipts, style: context.text.titleMedium)),
              const Icon(Icons.chevron_right), // mirrors itself right to left
            ],
          ),
        ),
      ]);
    }
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: children);
  }
}

class _Note extends StatelessWidget {
  const _Note({required this.icon, required this.text});

  final IconData icon;
  final String text;

  @override
  Widget build(BuildContext context) {
    final muted = context.colors.onSurfaceVariant;
    return Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Icon(icon, size: 20, color: muted),
        const SizedBox(width: Space.sm),
        Expanded(
          child: Text(text, style: context.text.bodyMedium?.copyWith(color: muted)),
        ),
      ],
    );
  }
}

/// From photo to saved receipt: reading, then the lines to check and fix, then save.
class ReceiptReviewScreen extends StatelessWidget {
  const ReceiptReviewScreen({super.key, required this.imagePaths});

  /// The receipt's photos, top to bottom.
  final List<String> imagePaths;

  @override
  Widget build(BuildContext context) {
    final tools = context.read<ReceiptTools>();
    return ChangeNotifierProvider(
      create: (c) =>
          ReceiptReview(api: tools.api!, reader: tools.reader, area: c.read<Settings>().area)
            ..start(imagePaths),
      child: const _ReviewBody(),
    );
  }
}

class _ReviewBody extends StatelessWidget {
  const _ReviewBody();

  Future<void> _save(BuildContext context, ReceiptReview r) async {
    final l = L10n.of(context);
    final ok = await r.save();
    if (!context.mounted) return;
    final messenger = ScaffoldMessenger.of(context);
    if (!ok) {
      r.clearError();
      messenger.showSnackBar(SnackBar(content: Text(l.receiptSaveFailed)));
      return;
    }
    messenger.showSnackBar(SnackBar(content: Text(l.receiptSaved)));
    await Navigator.of(context).pushReplacement(
      MaterialPageRoute(builder: (_) => ReceiptDetailScreen(receiptId: r.saved!.id)),
    );
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final r = context.watch<ReceiptReview>();
    final Widget body = switch (r.step) {
      ReviewStep.reading || ReviewStep.matching => _Working(
        text: r.step == ReviewStep.reading ? l.receiptReading : l.receiptMatching,
        hint: r.step == ReviewStep.matching ? l.receiptWaitHint : null,
      ),
      ReviewStep.nothing => EmptyView(
        icon: Icons.receipt_long,
        title: l.receiptNothingTitle,
        message: l.receiptNothingBody,
        actionLabel: l.retakePhoto,
        onAction: () => Navigator.of(context).pop(),
      ),
      ReviewStep.failed => ErrorView(
        message: errorMessage(context, r.error),
        onRetry: r.canRetry ? r.retry : () => Navigator.of(context).pop(),
      ),
      _ => const _ReviewList(),
    };
    final canSave = r.step == ReviewStep.ready || r.step == ReviewStep.saving;
    return Scaffold(
      appBar: AppBar(title: Text(l.receiptReviewTitle)),
      body: body,
      bottomNavigationBar: canSave
          ? SafeArea(
              child: Padding(
                padding: const EdgeInsets.fromLTRB(Space.lg, Space.sm, Space.lg, Space.lg),
                child: PrimaryButton(
                  key: const Key('save-receipt'),
                  label: l.saveReceipt,
                  icon: Icons.check,
                  onPressed: r.step == ReviewStep.ready ? () => _save(context, r) : null,
                ),
              ),
            )
          : null,
    );
  }
}

class _Working extends StatelessWidget {
  const _Working({required this.text, this.hint});

  final String text;
  final String? hint;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(Space.xl),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const CircularProgressIndicator(),
            const SizedBox(height: Space.xl),
            Text(text, style: context.text.titleMedium, textAlign: TextAlign.center),
            if (hint != null) ...[
              const SizedBox(height: Space.sm),
              Text(
                hint!,
                style: context.text.bodyMedium?.copyWith(color: context.colors.onSurfaceVariant),
                textAlign: TextAlign.center,
              ),
            ],
          ],
        ),
      ),
    );
  }
}

class _ReviewList extends StatelessWidget {
  const _ReviewList();

  Future<void> _pickStore(BuildContext context, ReceiptReview r) async {
    final l = L10n.of(context);
    final picked = await showModalBottomSheet<ReceiptStore>(
      context: context,
      showDragHandle: true,
      isScrollControlled: true,
      builder: (c) => SafeArea(
        child: ListView(
          shrinkWrap: true,
          padding: const EdgeInsets.only(bottom: Space.lg),
          children: [
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: Space.lg),
              child: Text(l.pickStoreTitle, style: c.text.titleLarge),
            ),
            const SizedBox(height: Space.sm),
            for (final s in r.scan?.stores ?? const <ReceiptStore>[])
              ListTile(
                key: Key('store-${s.id}'),
                leading: Icon(
                  s.id == r.store?.id ? Icons.radio_button_checked : Icons.radio_button_off,
                  color: c.colors.primary,
                ),
                title: Text(_chain(c, s.chainNameHe, s.chainNameEn)),
                subtitle: Text('${s.name} · ${l.storeMatches(s.matches)}'),
                onTap: () => Navigator.of(c).pop(s),
              ),
          ],
        ),
      ),
    );
    if (picked == null || picked.id == r.store?.id || !context.mounted) return;
    if (r.edited) {
      final go = await showDialog<bool>(
        context: context,
        builder: (c) => AlertDialog(
          title: Text(l.changeStoreTitle),
          content: Text(l.changeStoreBody),
          actions: [
            TextButton(onPressed: () => Navigator.of(c).pop(false), child: Text(l.cancel)),
            FilledButton(onPressed: () => Navigator.of(c).pop(true), child: Text(l.change)),
          ],
        ),
      );
      if (go != true) return;
    }
    await r.changeStore(picked);
  }

  Future<void> _pickDate(BuildContext context, ReceiptReview r) async {
    final now = DateTime.now();
    final d = await showDatePicker(
      context: context,
      initialDate: r.date ?? now,
      firstDate: now.subtract(const Duration(days: 365)),
      lastDate: now,
    );
    if (d != null) r.setDate(d);
  }

  Future<void> _edit(BuildContext context, ReceiptReview r, int i) async {
    final l = L10n.of(context);
    final result = await showModalBottomSheet<_LineEdit>(
      context: context,
      showDragHandle: true,
      isScrollControlled: true,
      builder: (_) => _LineEditor(line: r.lines[i]),
    );
    if (result == null || !context.mounted) return;
    if (result.remove) {
      final gone = r.removeLine(i);
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(l.lineRemoved),
          action: SnackBarAction(label: l.undo, onPressed: () => r.insertLine(i, gone)),
        ),
      );
    } else if (result.line != null) {
      r.replaceLine(i, result.line!);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final r = context.watch<ReceiptReview>();
    final store = r.store;
    final lines = r.lines;
    final items = lines.where((x) => !x.isDiscount).length;
    return ListView(
      padding: const EdgeInsets.all(Space.lg),
      children: [
        AppCard(
          child: Column(
            children: [
              _HeaderRow(
                key: const Key('receipt-store'),
                icon: Icons.storefront_outlined,
                title: store == null
                    ? l.receiptStoreUnknown
                    : _chain(context, store.chainNameHe, store.chainNameEn),
                subtitle: store?.name,
                action: (r.scan?.stores.isNotEmpty ?? false) ? () => _pickStore(context, r) : null,
              ),
              const Divider(height: Space.lg),
              _HeaderRow(
                key: const Key('receipt-date'),
                icon: Icons.event_outlined,
                title: r.date == null ? l.receiptDateLabel : formatDate(context, r.date!),
                subtitle: r.scan?.time,
                action: () => _pickDate(context, r),
              ),
              const Divider(height: Space.lg),
              _TotalRow(review: r),
            ],
          ),
        ),
        if (r.toCheck > 0) ...[
          const SizedBox(height: Space.md),
          _WarningNote(
            key: const Key('check-note'),
            icon: Icons.price_change_outlined,
            text: l.receiptCheckPrices(r.toCheck),
          ),
        ],
        if (r.unmatched > 0) ...[
          const SizedBox(height: Space.md),
          Container(
            key: const Key('unmatched-note'),
            padding: const EdgeInsets.all(Space.md),
            decoration: BoxDecoration(
              color: context.sft.warningContainer,
              borderRadius: BorderRadius.circular(Corner.md),
            ),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Icon(Icons.help_outline, color: context.sft.onWarningContainer),
                const SizedBox(width: Space.sm),
                Expanded(
                  child: Text(
                    l.receiptUnmatched(r.unmatched),
                    style: context.text.bodyMedium?.copyWith(color: context.sft.onWarningContainer),
                  ),
                ),
              ],
            ),
          ),
        ],
        const SizedBox(height: Space.md),
        SectionHeader(l.receiptItemCount(items)),
        for (var i = 0; i < lines.length; i++)
          ReceiptLineTile(
            key: Key('line-$i'),
            line: lines[i],
            showMatch: true,
            onTap: () => _edit(context, r, i),
          ),
        const SizedBox(height: Space.lg),
        if (r.canAddPhoto) _AddPhoto(review: r),
      ],
    );
  }
}

/// A long receipt in parts: a photo of the rest, read and matched with the photos before.
class _AddPhoto extends StatelessWidget {
  const _AddPhoto({required this.review});

  final ReceiptReview review;

  Future<void> _add(BuildContext context) async {
    final l = L10n.of(context);
    final photos = context.read<ReceiptTools>().photos;
    final from = await showModalBottomSheet<PhotoFrom>(
      context: context,
      showDragHandle: true,
      builder: (c) => SafeArea(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            ListTile(
              key: const Key('add-photo-camera'),
              leading: const Icon(Icons.photo_camera_outlined),
              title: Text(l.takePhoto),
              onTap: () => Navigator.of(c).pop(PhotoFrom.camera),
            ),
            ListTile(
              key: const Key('add-photo-scan'),
              leading: const Icon(Icons.document_scanner_outlined),
              title: Text(l.scanDocument),
              onTap: () => Navigator.of(c).pop(PhotoFrom.scanner),
            ),
            ListTile(
              key: const Key('add-photo-gallery'),
              leading: const Icon(Icons.photo_library_outlined),
              title: Text(l.chooseFromGallery),
              onTap: () => Navigator.of(c).pop(PhotoFrom.gallery),
            ),
          ],
        ),
      ),
    );
    if (from == null) return;
    List<String> paths;
    try {
      paths = await photos.get(from);
    } catch (_) {
      paths = const [];
    }
    if (paths.isEmpty || !context.mounted) return;
    final messenger = ScaffoldMessenger.of(context);
    if (!await review.addPhoto(paths)) {
      messenger.showSnackBar(SnackBar(content: Text(l.photoUnreadable)));
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final muted = context.colors.onSurfaceVariant;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        SecondaryButton(
          key: const Key('add-photo'),
          label: l.addPhoto,
          icon: Icons.add_a_photo_outlined,
          onPressed: () => _add(context),
        ),
        const SizedBox(height: Space.xs),
        Text(
          review.photos > 1 ? '${l.photoCount(review.photos)} · ${l.addPhotoHint}' : l.addPhotoHint,
          style: context.text.bodySmall?.copyWith(color: muted),
          textAlign: TextAlign.center,
        ),
      ],
    );
  }
}

class _HeaderRow extends StatelessWidget {
  const _HeaderRow({
    super.key,
    required this.icon,
    required this.title,
    this.subtitle,
    this.action,
  });

  final IconData icon;
  final String title;
  final String? subtitle;
  final VoidCallback? action;

  @override
  Widget build(BuildContext context) {
    return Row(
      children: [
        Icon(icon, color: context.colors.primary),
        const SizedBox(width: Space.md),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(title, style: context.text.titleMedium),
              if (subtitle != null && subtitle!.isNotEmpty)
                Text(
                  subtitle!,
                  style: context.text.bodySmall?.copyWith(color: context.colors.onSurfaceVariant),
                ),
            ],
          ),
        ),
        if (action != null) TextButton(onPressed: action, child: Text(L10n.of(context).change)),
      ],
    );
  }
}

class _TotalRow extends StatelessWidget {
  const _TotalRow({required this.review});

  final ReceiptReview review;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final sum = formatPrice(context, review.sum);
    final total = review.total;
    final ok = review.adds;
    final text = total == null
        ? l.receiptSum(sum)
        : ok
        ? l.receiptTotalOk(sum)
        : l.receiptTotalOff(sum, formatPrice(context, total));
    final color = ok ? context.sft.saving : (total == null ? null : context.sft.warning);
    return Row(
      key: const Key('receipt-total'),
      children: [
        Icon(
          ok ? Icons.check_circle : (total == null ? Icons.functions : Icons.error_outline),
          color: color ?? context.colors.primary,
        ),
        const SizedBox(width: Space.md),
        Expanded(child: Text(text, style: context.text.bodyLarge)),
      ],
    );
  }
}

/// One line of a receipt. With [showMatch], says whether the product and price were found.
/// A highlighted note above the receipt's lines.
class _WarningNote extends StatelessWidget {
  const _WarningNote({super.key, required this.icon, required this.text});

  final IconData icon;
  final String text;

  @override
  Widget build(BuildContext context) {
    final on = context.sft.onWarningContainer;
    return Container(
      padding: const EdgeInsets.all(Space.md),
      decoration: BoxDecoration(
        color: context.sft.warningContainer,
        borderRadius: BorderRadius.circular(Corner.md),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, color: on),
          const SizedBox(width: Space.sm),
          Expanded(
            child: Text(text, style: context.text.bodyMedium?.copyWith(color: on)),
          ),
        ],
      ),
    );
  }
}

class ReceiptLineTile extends StatelessWidget {
  const ReceiptLineTile({super.key, required this.line, this.showMatch = false, this.onTap});

  final ReceiptLine line;
  final bool showMatch;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final muted = context.colors.onSurfaceVariant;
    // A discount says "Discount" next to it, so its amount needs no minus sign.
    final price = Text(
      formatPrice(context, line.amount.abs()),
      style: line.isDiscount
          ? context.text.bodyMedium?.copyWith(color: context.sft.saving)
          : context.text.titleSmall,
    );
    if (line.isDiscount) {
      return Padding(
        padding: const EdgeInsetsDirectional.only(start: 40),
        child: InkWell(
          onTap: onTap,
          borderRadius: BorderRadius.circular(Corner.sm),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: Space.md, vertical: Space.xs),
            child: Row(
              children: [
                Icon(Icons.local_offer_outlined, size: 16, color: context.sft.saving),
                const SizedBox(width: Space.sm),
                Expanded(
                  child: Text(l.discount, style: context.text.bodyMedium?.copyWith(color: muted)),
                ),
                price,
              ],
            ),
          ),
        ),
      );
    }
    final details = <String>[
      if (showMatch && line.checkAmount) l.lineCheckPrice,
      if (line.weightKg != null && line.unitPrice != null)
        l.weighed(_kg(line.weightKg!), formatPrice(context, line.unitPrice!)),
      if (showMatch)
        switch (line.match) {
          LineMatch.price => l.lineMatchPrice,
          LineMatch.product when line.shelfPrice != null => l.lineMatchProduct(
            formatPrice(context, line.shelfPrice!),
          ),
          LineMatch.none || null when line.productId == null => l.lineMatchNone,
          _ => '',
        },
    ].where((s) => s.isNotEmpty).join(' · ');
    final (icon, color) = switch (line.match) {
      _ when line.checkAmount => (Icons.price_change_outlined, context.sft.warning),
      _ when line.productId == null => (Icons.help_outline, context.sft.warning),
      LineMatch.price => (Icons.check_circle, context.sft.saving),
      _ => (Icons.check_circle_outline, context.colors.primary),
    };
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(Corner.md),
      child: ConstrainedBox(
        constraints: const BoxConstraints(minHeight: 56),
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: Space.md, vertical: Space.sm),
          child: Row(
            children: [
              if (showMatch) ...[
                Icon(icon, color: color, size: 22),
                const SizedBox(width: Space.md),
              ],
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(lineName(context, line), style: context.text.titleSmall),
                    if (details.isNotEmpty)
                      Text(details, style: context.text.bodySmall?.copyWith(color: muted)),
                  ],
                ),
              ),
              const SizedBox(width: Space.md),
              price,
            ],
          ),
        ),
      ),
    );
  }
}

class _LineEdit {
  const _LineEdit({this.line, this.remove = false});
  final ReceiptLine? line;
  final bool remove;
}

/// Fix one line: choose its product (a suggestion or a search), its price, or remove it.
class _LineEditor extends StatefulWidget {
  const _LineEditor({required this.line});

  final ReceiptLine line;

  @override
  State<_LineEditor> createState() => _LineEditorState();
}

class _LineEditorState extends State<_LineEditor> {
  late final _amount = TextEditingController(
    text: (widget.line.amount.abs() / 100).toStringAsFixed(2),
  );
  final _query = TextEditingController();
  late int? _productId = widget.line.productId;
  late String? _name = widget.line.name;
  int? _shelf;
  List<Product>? _found;
  bool _searching = false;

  @override
  void dispose() {
    _amount.dispose();
    _query.dispose();
    super.dispose();
  }

  Future<void> _search(String q) async {
    if (q.trim().isEmpty) return;
    setState(() => _searching = true);
    try {
      final found = await context.read<PriceApi>().search(q.trim());
      if (mounted) setState(() => _found = found);
    } catch (_) {
      if (mounted) setState(() => _found = const []);
    } finally {
      if (mounted) setState(() => _searching = false);
    }
  }

  void _choose(int id, String name, int? shelf) => setState(() {
    _productId = id;
    _name = name;
    _shelf = shelf;
  });

  void _done() {
    final parsed = double.tryParse(_amount.text.replaceAll(',', '.').trim());
    var line = widget.line;
    if (parsed != null && parsed >= 0) {
      final agorot = (parsed * 100).round();
      line = line.withAmount(line.isDiscount ? -agorot : agorot);
    }
    if (_productId != null && _productId != widget.line.productId) {
      line = line.withProduct(_productId!, _name ?? '', shelf: _shelf);
    }
    Navigator.of(context).pop(_LineEdit(line: line));
  }

  Widget _option(int id, String name, String? sub) => ListTile(
    key: Key('option-$id'),
    contentPadding: EdgeInsets.zero,
    leading: Icon(
      _productId == id ? Icons.radio_button_checked : Icons.radio_button_off,
      color: context.colors.primary,
    ),
    title: Text(name),
    subtitle: sub == null ? null : Text(sub),
    onTap: () => _choose(id, name, null),
  );

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final line = widget.line;
    final inset = MediaQuery.viewInsetsOf(context).bottom;
    return Padding(
      padding: EdgeInsets.only(bottom: inset),
      child: SafeArea(
        child: ConstrainedBox(
          constraints: BoxConstraints(maxHeight: MediaQuery.sizeOf(context).height * 0.85),
          child: ListView(
            shrinkWrap: true,
            padding: const EdgeInsets.fromLTRB(Space.lg, 0, Space.lg, Space.lg),
            children: [
              Text(l.editLine, style: context.text.titleLarge),
              const SizedBox(height: Space.xs),
              Text(lineName(context, line), style: context.text.bodyMedium),
              const SizedBox(height: Space.lg),
              TextField(
                key: const Key('line-amount'),
                controller: _amount,
                keyboardType: const TextInputType.numberWithOptions(decimal: true),
                decoration: InputDecoration(labelText: l.linePaid),
              ),
              if (!line.isDiscount) ...[
                if (line.options.isNotEmpty) ...[
                  const SizedBox(height: Space.lg),
                  SectionHeader(l.suggestions),
                  for (final o in line.options)
                    _option(
                      o.productId,
                      o.name,
                      o.shelfPrice == null ? null : formatPrice(context, o.shelfPrice!),
                    ),
                ],
                const SizedBox(height: Space.lg),
                TextField(
                  key: const Key('line-search'),
                  controller: _query,
                  textInputAction: TextInputAction.search,
                  onSubmitted: _search,
                  decoration: InputDecoration(
                    hintText: l.searchProduct,
                    prefixIcon: const Icon(Icons.search),
                  ),
                ),
                if (_searching)
                  const Padding(
                    padding: EdgeInsets.all(Space.lg),
                    child: Center(child: CircularProgressIndicator()),
                  ),
                if (!_searching && _found != null && _found!.isEmpty)
                  Padding(
                    padding: const EdgeInsets.all(Space.md),
                    child: Text(l.noResults, style: context.text.bodyMedium),
                  ),
                if (!_searching)
                  for (final p in (_found ?? const <Product>[]).take(8))
                    _option(p.id, p.nameHe, p.manufacturer),
              ],
              const SizedBox(height: Space.xl),
              PrimaryButton(key: const Key('line-done'), label: l.done, onPressed: _done),
              const SizedBox(height: Space.sm),
              TextButton.icon(
                key: const Key('line-remove'),
                onPressed: () => Navigator.of(context).pop(const _LineEdit(remove: true)),
                icon: Icon(Icons.delete_outline, color: context.colors.error),
                label: Text(l.removeLine, style: TextStyle(color: context.colors.error)),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// The saved receipts, newest first.
class MyReceiptsScreen extends StatelessWidget {
  const MyReceiptsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final api = context.read<ReceiptTools>().api!;
    return Scaffold(
      appBar: AppBar(title: Text(l.myReceipts)),
      body: AsyncView<List<SavedReceipt>>(
        load: api.list,
        builder: (context, receipts, reload) {
          if (receipts.isEmpty) {
            return EmptyView(
              icon: Icons.receipt_long,
              title: l.receiptsEmptyTitle,
              message: l.receiptsEmptyBody,
              actionLabel: l.scanReceipt,
              onAction: () => Navigator.of(context).pop(),
            );
          }
          return RefreshIndicator(
            onRefresh: () async => reload(),
            child: ListView.separated(
              padding: const EdgeInsets.all(Space.lg),
              itemCount: receipts.length,
              separatorBuilder: (_, _) => const SizedBox(height: Space.sm),
              itemBuilder: (context, i) {
                final r = receipts[i];
                final chain = _chain(context, r.chainNameHe, r.chainNameEn);
                return AppCard(
                  key: Key('receipt-${r.id}'),
                  onTap: () async {
                    final deleted = await Navigator.of(context).push<bool>(
                      MaterialPageRoute(builder: (_) => ReceiptDetailScreen(receiptId: r.id)),
                    );
                    if (deleted == true) reload();
                  },
                  child: Row(
                    children: [
                      Icon(Icons.receipt_long, color: context.colors.primary),
                      const SizedBox(width: Space.md),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              chain.isEmpty ? l.receiptStoreUnknown : chain,
                              style: context.text.titleMedium,
                            ),
                            Text(
                              [
                                formatDate(context, r.date),
                                if (r.storeName != null) r.storeName!,
                                l.receiptItemCount(r.items),
                              ].join(' · '),
                              style: context.text.bodySmall?.copyWith(
                                color: context.colors.onSurfaceVariant,
                              ),
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(width: Space.md),
                      Text(formatPrice(context, r.paid), style: context.text.titleMedium),
                    ],
                  ),
                );
              },
            ),
          );
        },
      ),
    );
  }
}

/// One saved receipt; pops true after it was deleted.
class ReceiptDetailScreen extends StatelessWidget {
  const ReceiptDetailScreen({super.key, required this.receiptId});

  final int receiptId;

  Future<void> _delete(BuildContext context) async {
    final l = L10n.of(context);
    final api = context.read<ReceiptTools>().api!;
    final go = await showDialog<bool>(
      context: context,
      builder: (c) => AlertDialog(
        title: Text(l.deleteReceipt),
        content: Text(l.deleteReceiptBody),
        actions: [
          TextButton(onPressed: () => Navigator.of(c).pop(false), child: Text(l.cancel)),
          FilledButton(
            key: const Key('confirm-delete'),
            style: FilledButton.styleFrom(backgroundColor: c.colors.error),
            onPressed: () => Navigator.of(c).pop(true),
            child: Text(l.delete),
          ),
        ],
      ),
    );
    if (go != true || !context.mounted) return;
    final messenger = ScaffoldMessenger.of(context);
    try {
      await api.delete(receiptId);
    } catch (e) {
      if (context.mounted) {
        messenger.showSnackBar(SnackBar(content: Text(errorMessage(context, e))));
      }
      return;
    }
    messenger.showSnackBar(SnackBar(content: Text(l.receiptDeleted)));
    if (context.mounted) Navigator.of(context).pop(true);
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final api = context.read<ReceiptTools>().api!;
    return Scaffold(
      appBar: AppBar(
        title: Text(l.myReceipts),
        actions: [
          IconButton(
            key: const Key('delete-receipt'),
            tooltip: l.deleteReceipt,
            icon: const Icon(Icons.delete_outline),
            onPressed: () => _delete(context),
          ),
        ],
      ),
      body: AsyncView<SavedReceipt>(
        load: () => api.get(receiptId),
        builder: (context, r, _) {
          final chain = _chain(context, r.chainNameHe, r.chainNameEn);
          return ListView(
            padding: const EdgeInsets.all(Space.lg),
            children: [
              AppCard(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      chain.isEmpty ? l.receiptStoreUnknown : chain,
                      style: context.text.titleLarge,
                    ),
                    if (r.storeName != null) Text(r.storeName!, style: context.text.bodyMedium),
                    const SizedBox(height: Space.sm),
                    Text(
                      [formatDate(context, r.date), ?r.time].join(' · '),
                      style: context.text.bodyMedium?.copyWith(
                        color: context.colors.onSurfaceVariant,
                      ),
                    ),
                    const Divider(height: Space.xl),
                    Row(
                      children: [
                        Expanded(child: Text(l.receiptPaid, style: context.text.titleMedium)),
                        Text(
                          formatPrice(context, r.paid),
                          key: const Key('receipt-paid'),
                          style: context.text.headlineSmall,
                        ),
                      ],
                    ),
                  ],
                ),
              ),
              const SizedBox(height: Space.md),
              SectionHeader(l.receiptItemCount(r.items)),
              for (final line in r.lines)
                ReceiptLineTile(
                  line: line,
                  onTap: line.productId == null
                      ? null
                      : () => Navigator.of(context).push(
                          MaterialPageRoute(
                            builder: (_) => ProductScreen(productId: line.productId),
                          ),
                        ),
                ),
            ],
          );
        },
      ),
    );
  }
}
