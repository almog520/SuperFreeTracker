import 'dart:math' as math;

import 'package:fl_chart/fl_chart.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';
import '../widgets/async_view.dart';

/// One product: where it costs what nearby, its price history at a branch, and whether the
/// deal there is real. Opened by barcode (scan) or by id (search, deals).
class ProductScreen extends StatelessWidget {
  const ProductScreen({super.key, this.productId, this.barcode})
    : assert(productId != null || barcode != null);

  final int? productId;
  final String? barcode;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final api = context.read<PriceApi>();
    final area = context.watch<Settings>().area;
    return Scaffold(
      appBar: AppBar(),
      body: AsyncView<ProductDetail>(
        deps: (area.radiusKm, area.lat, area.lon, Object.hashAllUnordered(area.clubs)),
        load: () =>
            barcode != null ? api.productByBarcode(barcode!, area) : api.product(productId!, area),
        notFound: (context) => EmptyView(
          icon: Icons.qr_code_scanner,
          title: l.unknownBarcodeTitle,
          message: l.unknownBarcodeBody,
          actionLabel: l.scanAgain,
          onAction: () => Navigator.of(context).maybePop(),
        ),
        builder: (context, d, _) => _ProductBody(detail: d),
      ),
    );
  }
}

class _ProductBody extends StatefulWidget {
  const _ProductBody({required this.detail});

  final ProductDetail detail;

  @override
  State<_ProductBody> createState() => _ProductBodyState();
}

class _ProductBodyState extends State<_ProductBody> {
  int? _storeId;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final p = widget.detail.product;
    final prices = [...widget.detail.prices]..sort((a, b) => a.price.compareTo(b.price));
    final selected = prices.where((s) => s.store.id == _storeId).firstOrNull ?? prices.firstOrNull;
    final list = context.watch<ShoppingList>();
    final he = Localizations.localeOf(context).languageCode == 'he';
    return ListView(
      padding: const EdgeInsets.all(Space.lg),
      children: [
        Text(p.nameHe, style: context.text.headlineSmall),
        if (p.manufacturer != null)
          Text(
            p.manufacturer!,
            style: context.text.bodyMedium?.copyWith(color: context.colors.onSurfaceVariant),
          ),
        if (p.barcode != null)
          Text(
            p.barcode!,
            style: context.text.bodySmall?.copyWith(color: context.colors.onSurfaceVariant),
          ),
        const SizedBox(height: Space.lg),
        PrimaryButton(
          key: const Key('add-to-list'),
          label: list.contains(p.id) ? l.inList : l.addToList,
          icon: list.contains(p.id) ? Icons.check : Icons.add_shopping_cart,
          onPressed: () {
            list.add(p.id, p.nameHe);
            ScaffoldMessenger.of(context)
              ..hideCurrentSnackBar()
              ..showSnackBar(SnackBar(content: Text(l.added)));
          },
        ),
        if (selected != null) ...[
          const SizedBox(height: Space.xl),
          SectionHeader(l.priceHistory(isolate(selected.store.name))),
          _History(productId: p.id, storeId: selected.store.id),
        ],
        const SizedBox(height: Space.xl),
        SectionHeader(l.pricesNearby),
        if (prices.isEmpty)
          Text(l.noStoresBody)
        else
          for (final s in prices)
            Padding(
              padding: const EdgeInsets.only(bottom: Space.xs),
              child: PriceRow(
                key: Key('price-${s.store.id}'),
                selected: s.store.id == selected?.store.id,
                onTap: () => setState(() => _storeId = s.store.id),
                title:
                    '${isolate(he ? s.store.chainNameHe : s.store.chainNameEn)} · ${isolate(s.store.name)}',
                subtitle: [
                  isolate(l.kmAway(formatKm(context, s.store.distanceKm))),
                  if (s.dealText != null) isolate(s.dealText!),
                  if (s.dealMinQty != null && s.dealMinQty! > 1)
                    l.dealMinQty(s.dealMinQty!.round().toString()),
                ].join('  ·  '),
                price: PriceText(price: s.price, regular: s.regular),
              ),
            ),
      ],
    );
  }
}

class _History extends StatelessWidget {
  const _History({required this.productId, required this.storeId});

  final int productId;
  final int storeId;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final api = context.read<PriceApi>();
    final clubs = context.watch<Settings>().clubs;
    return AsyncView<PriceHistory>(
      deps: (storeId, Object.hashAllUnordered(clubs)),
      load: () => api.history(productId, storeId, clubs),
      builder: (context, h, _) => Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          VerdictBanner(verdict: h.verdict),
          const SizedBox(height: Space.md),
          if (h.periods.isNotEmpty) SizedBox(height: 180, child: PriceChart(history: h)),
          if (h.min != null && h.max != null) ...[
            const SizedBox(height: Space.sm),
            Text(
              l.last30Days(formatPrice(context, h.min!), formatPrice(context, h.max!)),
              style: context.text.bodySmall,
            ),
          ],
        ],
      ),
    );
  }
}

/// A step line of the price over time. Time runs left to right in both languages, like a
/// number line.
class PriceChart extends StatelessWidget {
  const PriceChart({super.key, required this.history, this.today});

  final PriceHistory history;
  final DateTime? today;

  /// Today's date; tests fix it so screenshots don't change with the calendar.
  static DateTime Function() clock = DateTime.now;

  @override
  Widget build(BuildContext context) {
    final periods = [...history.periods]..sort((a, b) => a.from.compareTo(b.from));
    final start = periods.first.from;
    final end = today ?? DateUtils.dateOnly(clock());
    double x(DateTime d) => d.difference(start).inHours / 24;
    final spots = [
      for (final p in periods) FlSpot(x(p.from), p.price / 100),
      FlSpot(math.max(x(end), x(periods.last.from)), periods.last.price / 100),
    ];
    final ys = spots.map((s) => s.y);
    final lo = ys.reduce(math.min), hi = ys.reduce(math.max);
    // A round step for about 4 labels: 0.1, 0.2, 0.5, 1, 2, 5, 10...
    final step = _niceStep(math.max(hi - lo, 0.4) / 4);
    final minY = math.max(0.0, ((lo - step) / step).floorToDouble() * step);
    final maxY = ((hi + step) / step).ceilToDouble() * step;
    final decimals = step < 1 ? (step < 0.1 ? 2 : 1) : 0;
    final c = context.colors;
    return Directionality(
      textDirection: TextDirection.ltr,
      child: Semantics(
        label: L10n.of(context).priceHistory(''),
        child: LineChart(
          LineChartData(
            minY: minY,
            maxY: maxY,
            gridData: FlGridData(
              drawVerticalLine: false,
              horizontalInterval: step,
              getDrawingHorizontalLine: (_) => FlLine(color: c.outlineVariant, strokeWidth: 1),
            ),
            borderData: FlBorderData(show: false),
            titlesData: FlTitlesData(
              topTitles: const AxisTitles(),
              rightTitles: const AxisTitles(),
              leftTitles: AxisTitles(
                sideTitles: SideTitles(
                  showTitles: true,
                  reservedSize: 52,
                  interval: step,
                  getTitlesWidget: (v, meta) => v == meta.min || v == meta.max
                      ? const SizedBox.shrink()
                      : SideTitleWidget(
                          meta: meta,
                          child: Text(
                            '₪${v.toStringAsFixed(decimals)}',
                            style: context.text.labelSmall,
                          ),
                        ),
                ),
              ),
              bottomTitles: AxisTitles(
                sideTitles: SideTitles(
                  showTitles: true,
                  reservedSize: 28,
                  interval: math.max(1, (spots.last.x / 4).ceilToDouble()),
                  getTitlesWidget: (v, meta) => SideTitleWidget(
                    meta: meta,
                    fitInside: SideTitleFitInsideData.fromTitleMeta(meta),
                    child: Text(
                      formatDate(
                        context,
                        start.add(Duration(hours: (v * 24).round())),
                        short: true,
                      ),
                      style: context.text.labelSmall,
                    ),
                  ),
                ),
              ),
            ),
            lineTouchData: LineTouchData(
              touchTooltipData: LineTouchTooltipData(
                getTooltipColor: (_) => c.inverseSurface,
                getTooltipItems: (spots) => [
                  for (final s in spots)
                    LineTooltipItem(
                      '₪${s.y.toStringAsFixed(2)}',
                      TextStyle(color: c.onInverseSurface),
                    ),
                ],
              ),
            ),
            lineBarsData: [
              LineChartBarData(
                spots: spots,
                isStepLineChart: true,
                color: c.primary,
                barWidth: 3,
                dotData: const FlDotData(show: false),
                belowBarData: BarAreaData(show: true, color: c.primary.withValues(alpha: 0.12)),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

double _niceStep(double raw) {
  final mag = math.pow(10, (math.log(raw) / math.ln10).floor()).toDouble();
  for (final m in [1, 2, 5, 10]) {
    if (raw <= m * mag) return m * mag;
  }
  return 10 * mag;
}
