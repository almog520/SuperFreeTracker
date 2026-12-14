import 'dart:async';

import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/alerts.dart';
import '../state/app_state.dart';
import '../widgets/async_view.dart';
import '../widgets/demo_banner.dart';
import 'alerts_screen.dart';
import 'home_shell.dart';
import 'product_screen.dart';

/// My list: search and add products, change quantities, remove; then compare.
class ListScreen extends StatefulWidget {
  const ListScreen({super.key});

  @override
  State<ListScreen> createState() => _ListScreenState();
}

class _ListScreenState extends State<ListScreen> {
  final _search = TextEditingController();
  Timer? _debounce;
  String _query = '';

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    // Ask about price drops for the list as it is now (skipped when nothing changed), once
    // this frame is built.
    final items = context.watch<ShoppingList>().items;
    final area = context.watch<Settings>().area;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted) context.read<PriceAlerts>().refresh(context.read<PriceApi>(), items, area);
    });
  }

  @override
  void dispose() {
    _debounce?.cancel();
    _search.dispose();
    super.dispose();
  }

  void _onChanged(String v) {
    _debounce?.cancel();
    _debounce = Timer(const Duration(milliseconds: 350), () {
      if (mounted) setState(() => _query = v.trim());
    });
  }

  void _clear() {
    _search.clear();
    setState(() => _query = '');
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final list = context.watch<ShoppingList>();
    final searching = _query.length >= 2;
    return Scaffold(
      appBar: AppBar(title: Text(l.navList), actions: const [AlertsButton()]),
      body: Column(
        children: [
          const DemoBanner(),
          Padding(
            padding: const EdgeInsets.fromLTRB(Space.lg, Space.sm, Space.lg, Space.sm),
            child: TextField(
              key: const Key('search'),
              controller: _search,
              onChanged: _onChanged,
              textInputAction: TextInputAction.search,
              onSubmitted: (v) => setState(() => _query = v.trim()),
              decoration: InputDecoration(
                hintText: l.searchHint,
                prefixIcon: const Icon(Icons.search),
                suffixIcon: _search.text.isEmpty
                    ? null
                    : IconButton(
                        tooltip: MaterialLocalizations.of(context).deleteButtonTooltip,
                        icon: const Icon(Icons.close),
                        onPressed: _clear,
                      ),
              ),
            ),
          ),
          Expanded(child: searching ? _results(context) : _items(context, list)),
          if (!searching && list.items.isNotEmpty)
            Padding(
              padding: const EdgeInsets.all(Space.lg),
              child: PrimaryButton(
                key: const Key('compare-button'),
                label: l.comparePrices,
                icon: Icons.storefront,
                onPressed: () => context.read<TabIndex>().value = TabIndex.compare,
              ),
            ),
        ],
      ),
    );
  }

  Widget _results(BuildContext context) {
    final l = L10n.of(context);
    final api = context.read<PriceApi>();
    return AsyncView<List<Product>>(
      deps: _query,
      load: () => api.search(_query),
      builder: (context, products, _) {
        if (products.isEmpty) {
          return EmptyView(icon: Icons.search_off, title: l.noResults, message: l.noResultsBody);
        }
        return ListView.separated(
          itemCount: products.length,
          separatorBuilder: (_, _) => const Divider(height: 1),
          itemBuilder: (context, i) {
            final p = products[i];
            return ListTile(
              minTileHeight: 64,
              title: Text(p.nameHe),
              subtitle: p.manufacturer == null ? null : Text(p.manufacturer!),
              onTap: () =>
                  Navigator.of(context)
                      .push(MaterialPageRoute(builder: (_) => ProductScreen(productId: p.id))),
              trailing: FilledButton.tonalIcon(
                key: Key('add-${p.id}'),
                onPressed: () {
                  context.read<ShoppingList>().add(p.id, p.nameHe);
                  ScaffoldMessenger.of(context)
                    ..hideCurrentSnackBar()
                    ..showSnackBar(SnackBar(content: Text(l.added)));
                },
                icon: const Icon(Icons.add),
                label: Text(l.add),
              ),
            );
          },
        );
      },
    );
  }

  Widget _items(BuildContext context, ShoppingList list) {
    final l = L10n.of(context);
    if (list.items.isEmpty) {
      return EmptyView(
        icon: Icons.shopping_cart_outlined,
        title: l.listEmptyTitle,
        message: l.listEmptyBody,
        actionLabel: l.scanTitle,
        onAction: () => context.read<TabIndex>().value = TabIndex.scan,
      );
    }
    return ListView.separated(
      itemCount: list.items.length,
      separatorBuilder: (_, _) => const Divider(height: 1),
      itemBuilder: (context, i) {
        final e = list.items[i];
        return ListTile(
          key: Key('item-${e.productId}'),
          minTileHeight: 64,
          contentPadding: const EdgeInsetsDirectional.only(start: Space.lg, end: Space.xs),
          title: Text(e.nameHe, maxLines: 2, overflow: TextOverflow.ellipsis),
          trailing: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              QtyStepper(
                qty: e.qty,
                lessLabel: l.decrease,
                moreLabel: l.increase,
                onChanged: (q) => list.setQty(e.productId, q),
              ),
              IconButton(
                key: Key('remove-${e.productId}'),
                tooltip: l.remove,
                icon: const Icon(Icons.delete_outline),
                onPressed: () {
                  final removed = list.remove(e.productId);
                  if (removed == null) return;
                  ScaffoldMessenger.of(context)
                    ..hideCurrentSnackBar()
                    ..showSnackBar(
                      SnackBar(
                        content: Text(l.removedItem(e.nameHe)),
                        action: SnackBarAction(
                          label: l.undo,
                          onPressed: () => list.restore(removed.$1, removed.$2),
                        ),
                      ),
                    );
                },
              ),
            ],
          ),
        );
      },
    );
  }
}

/// A bell with the number of new price drops; opens the alerts.
class AlertsButton extends StatelessWidget {
  const AlertsButton({super.key});

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final unseen = context.watch<PriceAlerts>().unseen;
    return IconButton(
      key: const Key('alerts-button'),
      tooltip: l.alertsTooltip,
      icon: Badge(
        isLabelVisible: unseen > 0,
        label: Text('$unseen'),
        child: Icon(unseen > 0 ? Icons.notifications_active : Icons.notifications_none),
      ),
      onPressed: () =>
          Navigator.of(context).push(MaterialPageRoute(builder: (_) => const AlertsScreen())),
    );
  }
}
