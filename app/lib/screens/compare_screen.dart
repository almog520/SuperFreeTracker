import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../widgets/async_view.dart';
import '../widgets/demo_banner.dart';
import 'home_shell.dart';

/// The list's total at each nearby branch, complete and cheapest first, and the clubs that
/// would make it cheaper.
class CompareScreen extends StatelessWidget {
  const CompareScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final list = context.watch<ShoppingList>();
    final settings = context.watch<Settings>();
    final api = context.read<PriceApi>();
    final area = settings.area;
    final items = list.items;
    return Scaffold(
      appBar: AppBar(title: Text(l.navCompare)),
      body: Column(
        children: [
          const DemoBanner(),
          Expanded(
            child: items.isEmpty
                ? EmptyView(
                    icon: Icons.storefront_outlined,
                    title: l.compareEmptyTitle,
                    message: l.compareEmptyBody,
                    actionLabel: l.goToList,
                    onAction: () => context.read<TabIndex>().value = TabIndex.list,
                  )
                : AsyncView<(List<StoreTotal>, List<ClubSaving>)>(
                    deps: (
                      Object.hashAll([for (final i in items) Object.hash(i.productId, i.qty)]),
                      area.radiusKm,
                      area.lat,
                      area.lon,
                      Object.hashAllUnordered(area.clubs),
                    ),
                    load: () async {
                      final r = await Future.wait([
                        api.compare(items, area),
                        api.clubSavings(items, area),
                      ]);
                      return (r[0] as List<StoreTotal>, r[1] as List<ClubSaving>);
                    },
                    builder: (context, data, _) =>
                        _Results(stores: data.$1, clubs: data.$2, itemCount: items.length),
                  ),
          ),
        ],
      ),
    );
  }
}

class _Results extends StatelessWidget {
  const _Results({required this.stores, required this.clubs, required this.itemCount});

  final List<StoreTotal> stores;
  final List<ClubSaving> clubs;
  final int itemCount;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    if (stores.isEmpty) {
      return EmptyView(
        icon: Icons.wrong_location_outlined,
        title: l.noStoresTitle,
        message: l.noStoresBody,
        actionLabel: l.openSettings,
        onAction: () => context.read<TabIndex>().value = TabIndex.settings,
      );
    }
    final he = Localizations.localeOf(context).languageCode == 'he';
    return ListView(
      padding: const EdgeInsets.all(Space.lg),
      children: [
        for (final (i, s) in stores.indexed) ...[
          _StoreCard(total: s, itemCount: itemCount, best: i == 0 && s.missing.isEmpty),
          const SizedBox(height: Space.md),
        ],
        if (clubs.isNotEmpty) ...[
          SectionHeader(l.clubSavingsTitle),
          for (final c in clubs) ...[
            AppCard(
              child: Row(
                children: [
                  Icon(
                    c.kind == 'credit_card' ? Icons.credit_card : Icons.card_membership,
                    color: context.colors.primary,
                  ),
                  const SizedBox(width: Space.md),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(he ? c.nameHe : c.nameEn, style: context.text.titleMedium),
                        const SizedBox(height: Space.xs),
                        Text(
                          l.clubSaving(formatPrice(context, c.saving)),
                          style: context.text.bodyMedium?.copyWith(color: context.sft.saving),
                        ),
                        Text(
                          (he ? c.joinInfoHe : c.joinInfoEn) ?? l.joinInfoUnknown,
                          style: context.text.bodySmall?.copyWith(
                            color: context.colors.onSurfaceVariant,
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: Space.md),
          ],
        ],
      ],
    );
  }
}

class _StoreCard extends StatelessWidget {
  const _StoreCard({required this.total, required this.itemCount, required this.best});

  final StoreTotal total;
  final int itemCount;
  final bool best;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final s = total.store;
    final he = Localizations.localeOf(context).languageCode == 'he';
    return AppCard(
      key: Key('store-${s.id}'),
      highlight: best,
      onTap: () =>
          Navigator.of(context)
              .push(MaterialPageRoute(builder: (_) => StoreDetailScreen(total: total))),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                if (best) ...[SavingBadge(label: l.cheapest), const SizedBox(height: Space.sm)],
                Text(he ? s.chainNameHe : s.chainNameEn, style: context.text.titleMedium),
                Text(
                  s.isPharmacy ? '${s.name} · ${l.drugstore}' : s.name,
                  style: context.text.bodyMedium?.copyWith(color: context.colors.onSurfaceVariant),
                ),
                const SizedBox(height: Space.xs),
                Text(l.kmAway(formatKm(context, s.distanceKm)), style: context.text.bodySmall),
                if (total.missing.isNotEmpty) ...[
                  const SizedBox(height: Space.xs),
                  Text(
                    l.missingItems(total.missing.length),
                    style: context.text.bodySmall?.copyWith(color: context.sft.warning),
                  ),
                ],
              ],
            ),
          ),
          const SizedBox(width: Space.md),
          Column(
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              PriceText(price: total.total, regular: total.regularTotal, large: true),
              if (total.saving > 0) ...[
                const SizedBox(height: Space.xs),
                Text(
                  l.youSave(formatPrice(context, total.saving)),
                  style: context.text.bodySmall?.copyWith(color: context.sft.saving),
                ),
              ],
            ],
          ),
        ],
      ),
    );
  }
}

/// One branch: each list line, its price and its deal.
class StoreDetailScreen extends StatelessWidget {
  const StoreDetailScreen({super.key, required this.total});

  final StoreTotal total;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final s = total.store;
    return Scaffold(
      appBar: AppBar(title: Text(s.name)),
      body: ListView(
        padding: const EdgeInsets.all(Space.lg),
        children: [
          AppCard(
            child: Row(
              children: [
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(l.branchDetails, style: context.text.titleSmall),
                      if (s.address != null || s.city != null)
                        Text([s.address, s.city].whereType<String>().join(', ')),
                      Text(l.kmAway(formatKm(context, s.distanceKm))),
                      if (s.pricesDate != null)
                        Text(
                          l.pricesFrom(formatDate(context, s.pricesDate!)),
                          style: context.text.bodySmall,
                        ),
                    ],
                  ),
                ),
                PriceText(price: total.total, regular: total.regularTotal, large: true),
              ],
            ),
          ),
          const SizedBox(height: Space.md),
          for (final line in total.lines)
            PriceRow(
              title: line.nameHe,
              subtitle: [
                '× ${line.qty.toStringAsFixed(line.qty % 1 == 0 ? 0 : 2)}',
                if (line.dealText != null) isolate(line.dealText!),
              ].join('  ·  '),
              price: PriceText(price: line.total, regular: (line.regular * line.qty).round()),
            ),
        ],
      ),
    );
  }
}
