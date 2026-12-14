import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/api.dart';
import '../data/models.dart';
import '../data/updates.dart';
import '../design/components.dart';
import '../background/alert_worker.dart';
import '../l10n/app_localizations.dart';
import '../state/alerts.dart';
import '../state/app_state.dart';
import '../widgets/async_view.dart';
import 'account_section.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  bool _locating = false;

  Future<void> _useGps() async {
    final l = L10n.of(context);
    final messenger = ScaffoldMessenger.of(context);
    setState(() => _locating = true);
    final ok = await context.read<Settings>().useLocation(context.read<LocationService>());
    if (!mounted) return;
    setState(() => _locating = false);
    if (!ok) messenger.showSnackBar(SnackBar(content: Text(l.locationDenied)));
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final s = context.watch<Settings>();
    final api = context.read<PriceApi>();
    final he = Localizations.localeOf(context).languageCode == 'he';
    return Scaffold(
      appBar: AppBar(title: Text(l.settingsTitle)),
      body: ListView(
        padding: const EdgeInsets.all(Space.lg),
        children: [
          SectionHeader(l.account),
          const AccountSection(),
          const SizedBox(height: Space.xl),
          SectionHeader(l.language),
          SegmentedButton<String>(
            key: const Key('language'),
            showSelectedIcon: false,
            segments: [
              ButtonSegment(value: '', label: Text(l.languageSystem)),
              const ButtonSegment(value: 'he', label: Text('עברית')),
              const ButtonSegment(value: 'en', label: Text('English')),
            ],
            selected: {s.language},
            onSelectionChanged: (v) => s.setLanguage(v.first),
          ),
          const SizedBox(height: Space.xl),
          SectionHeader(l.theme),
          SegmentedButton<ThemeMode>(
            showSelectedIcon: false,
            segments: [
              ButtonSegment(value: ThemeMode.system, label: Text(l.themeSystem)),
              ButtonSegment(
                value: ThemeMode.light,
                icon: const Icon(Icons.light_mode),
                label: Text(l.themeLight),
              ),
              ButtonSegment(
                value: ThemeMode.dark,
                icon: const Icon(Icons.dark_mode),
                label: Text(l.themeDark),
              ),
            ],
            selected: {s.theme},
            onSelectionChanged: (v) => s.setTheme(v.first),
          ),
          const SizedBox(height: Space.xl),
          SectionHeader(l.location),
          AppCard(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(
                      s.usingGps ? Icons.my_location : Icons.location_city,
                      color: context.colors.primary,
                    ),
                    const SizedBox(width: Space.md),
                    Expanded(
                      child: Text(
                        s.usingGps ? l.locationGps : l.locationHolon,
                        style: context.text.titleMedium,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: Space.md),
                Wrap(
                  spacing: Space.sm,
                  runSpacing: Space.sm,
                  children: [
                    SecondaryButton(
                      key: const Key('use-gps'),
                      label: l.useMyLocation,
                      icon: Icons.my_location,
                      expand: false,
                      onPressed: _locating ? null : _useGps,
                    ),
                    if (s.usingGps)
                      SecondaryButton(
                        label: l.locationHolon,
                        icon: Icons.location_city,
                        expand: false,
                        onPressed: s.useHolon,
                      ),
                  ],
                ),
              ],
            ),
          ),
          const SizedBox(height: Space.xl),
          SectionHeader(l.radius),
          Row(
            children: [
              Expanded(
                child: Slider(
                  key: const Key('radius'),
                  value: s.radiusKm.clamp(1, 25),
                  min: 1,
                  max: 25,
                  divisions: 24,
                  label: l.radiusValue(s.radiusKm.round().toString()),
                  onChanged: s.setRadius,
                ),
              ),
              SizedBox(
                width: 64,
                child: Text(
                  l.radiusValue(s.radiusKm.round().toString()),
                  textAlign: TextAlign.end,
                  style: context.text.titleMedium,
                ),
              ),
            ],
          ),
          SwitchListTile(
            key: const Key('include-drugstores'),
            contentPadding: EdgeInsets.zero,
            value: s.includeDrugstores,
            onChanged: s.setIncludeDrugstores,
            title: Text(l.includeDrugstores),
            subtitle: Text(l.includeDrugstoresHelp),
          ),
          const SizedBox(height: Space.xl),
          SectionHeader(l.alertsTitle),
          const _AlertsSwitch(),
          const SizedBox(height: Space.xl),
          SectionHeader(l.clubs),
          Text(
            l.clubsHelp,
            style: context.text.bodyMedium?.copyWith(color: context.colors.onSurfaceVariant),
          ),
          const SizedBox(height: Space.sm),
          AsyncView<List<Chain>>(
            load: api.chains,
            builder: (context, chains, _) => Column(
              children: [
                for (final ch in chains)
                  for (final c in ch.clubs.where((c) => c.isPublic))
                    CheckboxListTile(
                      key: Key('club-${c.id}'),
                      contentPadding: EdgeInsets.zero,
                      value: s.clubs.contains(c.id),
                      onChanged: (v) => s.toggleClub(c.id, v ?? false),
                      title: Text(he ? c.nameHe : c.nameEn),
                      subtitle: Text(
                        '${he ? ch.nameHe : ch.nameEn} · '
                        '${c.kind == 'credit_card' ? l.creditCard : l.club}',
                      ),
                    ),
              ],
            ),
          ),
          const SizedBox(height: Space.xl),
          SectionHeader(l.about),
          const _AboutCard(),
        ],
      ),
    );
  }
}

/// The app's version and a manual "Check for updates".
class _AboutCard extends StatelessWidget {
  const _AboutCard();

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final u = context.watch<Updater>();
    return AppCard(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            u.enabled ? l.appVersion('1.0.${u.currentBuild}') : l.appVersionLocal,
            style: context.text.titleMedium,
          ),
          if (u.phase == UpdatePhase.upToDate) ...[
            const SizedBox(height: Space.xs),
            Text(
              l.upToDate,
              key: const Key('up-to-date'),
              style: context.text.bodyMedium?.copyWith(color: context.colors.onSurfaceVariant),
            ),
          ],
          if (u.enabled) ...[
            const SizedBox(height: Space.md),
            SecondaryButton(
              key: const Key('check-updates'),
              label: l.checkForUpdates,
              icon: Icons.refresh,
              onPressed: u.phase == UpdatePhase.checking
                  ? null
                  : () {
                      u.dismissed = false;
                      u.check();
                    },
            ),
          ],
        ],
      ),
    );
  }
}

/// Phone notifications for price drops on the list (asks for Android's permission).
class _AlertsSwitch extends StatelessWidget {
  const _AlertsSwitch();

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final alerts = context.watch<PriceAlerts>();
    return SwitchListTile(
      key: const Key('alerts-notify'),
      contentPadding: EdgeInsets.zero,
      value: alerts.notify,
      title: Text(l.alertsNotify),
      subtitle: Text(l.alertsNotifyBody),
      onChanged: (on) async {
        final scheduler = context.read<AlertScheduler>();
        final messenger = ScaffoldMessenger.of(context);
        if (!on) {
          alerts.setNotify(false);
          await scheduler.disable();
          return;
        }
        if (await scheduler.enable()) {
          alerts.setNotify(true);
        } else {
          messenger.showSnackBar(SnackBar(content: Text(l.alertsNotifyDenied)));
        }
      },
    );
  }
}
