import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/alerts.dart';
import '../state/app_state.dart';
import '../widgets/async_view.dart';
import 'product_screen.dart';

/// Items on the list whose best price nearby fell in the last week, biggest drop first.
class AlertsScreen extends StatefulWidget {
  const AlertsScreen({super.key});

  @override
  State<AlertsScreen> createState() => _AlertsScreenState();
}

class _AlertsScreenState extends State<AlertsScreen> {
  /// What was new when the screen opened keeps its "New" mark while the screen is open.
  late final Set<String> _newOnOpen;

  @override
  void initState() {
    super.initState();
    final alerts = context.read<PriceAlerts>();
    _newOnOpen = {
      for (final a in alerts.alerts)
        if (alerts.isNew(a)) a.key,
    };
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted) context.read<PriceAlerts>().markAllSeen();
    });
  }

  Future<void> _refresh() async {
    final alerts = context.read<PriceAlerts>();
    await alerts.refresh(
      context.read<PriceApi>(),
      context.read<ShoppingList>().items,
      context.read<Settings>().area,
      force: true,
    );
    alerts.markAllSeen();
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final alerts = context.watch<PriceAlerts>();
    final Widget body;
    if (alerts.alerts.isEmpty && alerts.loading) {
      body = const LoadingView();
    } else if (alerts.alerts.isEmpty && alerts.error != null) {
      body = ErrorView(message: errorMessage(context, alerts.error!), onRetry: _refresh);
    } else if (alerts.alerts.isEmpty) {
      body = EmptyView(
        icon: Icons.notifications_none,
        title: l.alertsEmptyTitle,
        message: l.alertsEmptyBody,
      );
    } else {
      body = RefreshIndicator(
        onRefresh: _refresh,
        child: ListView.separated(
          padding: const EdgeInsets.all(Space.lg),
          itemCount: alerts.alerts.length,
          separatorBuilder: (_, _) => const SizedBox(height: Space.md),
          itemBuilder: (context, i) {
            final a = alerts.alerts[i];
            return _AlertCard(alert: a, isNew: _newOnOpen.contains(a.key));
          },
        ),
      );
    }
    return Scaffold(
      appBar: AppBar(title: Text(l.alertsTitle)),
      body: body,
    );
  }
}

class _AlertCard extends StatelessWidget {
  const _AlertCard({required this.alert, required this.isNew});

  final PriceAlert alert;
  final bool isNew;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final a = alert;
    final he = Localizations.localeOf(context).languageCode == 'he';
    return AppCard(
      key: Key('alert-${a.product.id}'),
      highlight: isNew,
      onTap: () =>
          Navigator.of(context)
              .push(MaterialPageRoute(builder: (_) => ProductScreen(productId: a.product.id))),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              SavingBadge(label: l.savePercent(a.dropPct.round().toString())),
              const SizedBox(width: Space.sm),
              Text(
                a.kind == 'deal' ? l.promotion : l.priceDrop,
                style: context.text.labelMedium?.copyWith(color: context.colors.onSurfaceVariant),
              ),
              const Spacer(),
              if (isNew)
                Text(
                  l.alertNew,
                  style: context.text.labelMedium?.copyWith(color: context.colors.primary),
                ),
            ],
          ),
          const SizedBox(height: Space.sm),
          Text(a.product.nameHe, style: context.text.titleMedium),
          Text(
            '${isolate(he ? a.store.chainNameHe : a.store.chainNameEn)} · ${isolate(a.store.name)} · '
            '${isolate(l.kmAway(formatKm(context, a.store.distanceKm)))}',
            style: context.text.bodySmall?.copyWith(color: context.colors.onSurfaceVariant),
          ),
          if (a.dealText != null) ...[
            const SizedBox(height: Space.xs),
            Text(isolate(a.dealText!), style: context.text.bodySmall),
          ],
          const SizedBox(height: Space.md),
          PriceText(price: a.price, regular: a.wasPrice),
          const SizedBox(height: Space.xs),
          Text(
            l.alertWas(formatPrice(context, a.wasPrice)),
            style: context.text.bodySmall?.copyWith(color: context.colors.onSurfaceVariant),
          ),
        ],
      ),
    );
  }
}
