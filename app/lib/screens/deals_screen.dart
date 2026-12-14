import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../widgets/async_view.dart';
import '../widgets/demo_banner.dart';
import 'product_screen.dart';

/// Today's biggest real savings nearby (fake deals are already filtered out by the service).
class DealsScreen extends StatelessWidget {
  const DealsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final area = context.watch<Settings>().area;
    final api = context.read<PriceApi>();
    return Scaffold(
      appBar: AppBar(title: Text(l.dealsTitle)),
      body: Column(
        children: [
          const DemoBanner(),
          Expanded(
            child: AsyncView<List<Deal>>(
              deps: (area.radiusKm, area.lat, area.lon, Object.hashAllUnordered(area.clubs)),
              load: () => api.deals(area),
              builder: (context, deals, reload) {
                if (deals.isEmpty) {
                  return EmptyView(
                    icon: Icons.local_offer_outlined,
                    title: l.dealsEmptyTitle,
                    message: l.dealsEmptyBody,
                  );
                }
                return RefreshIndicator(
                  onRefresh: () async => reload(),
                  child: ListView.separated(
                    padding: const EdgeInsets.all(Space.lg),
                    itemCount: deals.length,
                    separatorBuilder: (_, _) => const SizedBox(height: Space.md),
                    itemBuilder: (context, i) => _DealCard(deal: deals[i]),
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}

class _DealCard extends StatelessWidget {
  const _DealCard({required this.deal});

  final Deal deal;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final d = deal;
    final he = Localizations.localeOf(context).languageCode == 'he';
    final list = context.watch<ShoppingList>();
    final inList = list.contains(d.product.id);
    return AppCard(
      key: Key('deal-${d.product.id}-${d.store.id}'),
      onTap: () =>
          Navigator.of(context)
              .push(MaterialPageRoute(builder: (_) => ProductScreen(productId: d.product.id))),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              SavingBadge(label: l.savePercent(d.savingPct.round().toString())),
              const SizedBox(width: Space.sm),
              Text(
                d.kind == 'price_drop' ? l.priceDrop : l.promotion,
                style: context.text.labelMedium?.copyWith(color: context.colors.onSurfaceVariant),
              ),
            ],
          ),
          const SizedBox(height: Space.sm),
          Text(d.product.nameHe, style: context.text.titleMedium),
          Text(
            '${isolate(he ? d.store.chainNameHe : d.store.chainNameEn)} · ${isolate(d.store.name)} · '
            '${isolate(l.kmAway(formatKm(context, d.store.distanceKm)))}',
            style: context.text.bodySmall?.copyWith(color: context.colors.onSurfaceVariant),
          ),
          if (d.text != null || d.minQty > 1) ...[
            const SizedBox(height: Space.xs),
            Text(
              [
                if (d.text != null) isolate(d.text!),
                if (d.minQty > 1) l.dealMinQty(d.minQty.round().toString()),
              ].join('  ·  '),
              style: context.text.bodySmall,
            ),
          ],
          const SizedBox(height: Space.md),
          Row(
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              Expanded(
                child: PriceText(price: d.dealPrice, regular: d.regularPrice),
              ),
              const SizedBox(width: Space.md),
              FilledButton.tonalIcon(
                key: Key('deal-add-${d.product.id}'),
                onPressed: () {
                  list.add(d.product.id, d.product.nameHe);
                  ScaffoldMessenger.of(context)
                    ..hideCurrentSnackBar()
                    ..showSnackBar(SnackBar(content: Text(l.added)));
                },
                icon: Icon(inList ? Icons.check : Icons.add),
                label: Text(inList ? l.inList : l.add),
              ),
            ],
          ),
          if (d.verdict == 'great' || d.verdict == 'real') ...[
            const SizedBox(height: Space.md),
            VerdictBanner(verdict: d.verdict),
          ],
        ],
      ),
    );
  }
}
