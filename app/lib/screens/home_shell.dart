import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../l10n/app_localizations.dart';
import '../state/alerts.dart';
import 'alerts_screen.dart';
import '../widgets/update_banner.dart';
import 'compare_screen.dart';
import 'deals_screen.dart';
import 'list_screen.dart';
import 'scan_screen.dart';
import 'settings_screen.dart';

/// Which tab is open; any screen can switch tabs (e.g. "Compare prices" on the list).
class TabIndex extends ValueNotifier<int> {
  TabIndex() : super(0);
  static const list = 0, compare = 1, scan = 2, deals = 3, settings = 4;
}

class HomeShell extends StatefulWidget {
  const HomeShell({super.key});

  @override
  State<HomeShell> createState() => _HomeShellState();
}

class _HomeShellState extends State<HomeShell> {
  final _tab = TabIndex();
  late final PriceAlerts _alerts;

  @override
  void initState() {
    super.initState();
    _alerts = context.read<PriceAlerts>()..addListener(_openAlerts);
    WidgetsBinding.instance.addPostFrameCallback((_) => _openAlerts());
  }

  /// A tapped price-drop notification opens the list and its alerts.
  void _openAlerts() {
    if (!mounted || !_alerts.openRequested) return;
    _alerts.opened();
    _tab.value = TabIndex.list;
    Navigator.of(context).push(MaterialPageRoute(builder: (_) => const AlertsScreen()));
  }

  @override
  void dispose() {
    _alerts.removeListener(_openAlerts);
    _tab.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    return ChangeNotifierProvider.value(
      value: _tab,
      child: ValueListenableBuilder<int>(
        valueListenable: _tab,
        builder: (context, i, _) => Scaffold(
          body: switch (i) {
            TabIndex.compare => const CompareScreen(),
            TabIndex.scan => const ScanScreen(),
            TabIndex.deals => const DealsScreen(),
            TabIndex.settings => const SettingsScreen(),
            _ => const ListScreen(),
          },
          bottomNavigationBar: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              const UpdateBanner(),
              NavigationBar(
                selectedIndex: i,
                onDestinationSelected: (v) => _tab.value = v,
                destinations: [
                  NavigationDestination(
                    icon: const Icon(Icons.checklist_outlined),
                    selectedIcon: const Icon(Icons.checklist),
                    label: l.navList,
                  ),
                  NavigationDestination(
                    icon: const Icon(Icons.storefront_outlined),
                    selectedIcon: const Icon(Icons.storefront),
                    label: l.navCompare,
                  ),
                  NavigationDestination(icon: const Icon(Icons.qr_code_scanner), label: l.navScan),
                  NavigationDestination(
                    icon: const Icon(Icons.local_offer_outlined),
                    selectedIcon: const Icon(Icons.local_offer),
                    label: l.navDeals,
                  ),
                  NavigationDestination(
                    icon: const Icon(Icons.settings_outlined),
                    selectedIcon: const Icon(Icons.settings),
                    label: l.navSettings,
                  ),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }
}
