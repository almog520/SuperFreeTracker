import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/app_state.dart';

/// First launch: choose a language, then allow location (or not).
class OnboardingScreen extends StatefulWidget {
  const OnboardingScreen({super.key});

  @override
  State<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends State<OnboardingScreen> {
  int _step = 0;
  bool _busy = false;

  Future<void> _allowLocation() async {
    setState(() => _busy = true);
    final settings = context.read<Settings>();
    final messenger = ScaffoldMessenger.of(context);
    final denied = L10n.of(context).locationDenied;
    final ok = await settings.useLocation(context.read<LocationService>());
    if (!ok) messenger.showSnackBar(SnackBar(content: Text(denied)));
    settings.finishOnboarding();
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final s = context.watch<Settings>();
    final lang = s.language.isEmpty ? Localizations.localeOf(context).languageCode : s.language;
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(Space.xl),
          child: _step == 0
              ? Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    const Spacer(),
                    Icon(Icons.shopping_basket_outlined, size: 72, color: context.colors.primary),
                    const SizedBox(height: Space.xl),
                    Text(
                      l.welcomeTitle,
                      style: context.text.headlineMedium,
                      textAlign: TextAlign.center,
                    ),
                    const SizedBox(height: Space.md),
                    Text(l.welcomeBody, style: context.text.bodyLarge, textAlign: TextAlign.center),
                    const SizedBox(height: Space.xxl),
                    Text(
                      l.chooseLanguage,
                      style: context.text.titleMedium,
                      textAlign: TextAlign.center,
                    ),
                    const SizedBox(height: Space.md),
                    SegmentedButton<String>(
                      segments: const [
                        ButtonSegment(value: 'he', label: Text('עברית')),
                        ButtonSegment(value: 'en', label: Text('English')),
                      ],
                      selected: {lang == 'he' ? 'he' : 'en'},
                      onSelectionChanged: (v) => s.setLanguage(v.first),
                    ),
                    const Spacer(),
                    PrimaryButton(
                      label: l.continueLabel,
                      onPressed: () => setState(() => _step = 1),
                    ),
                  ],
                )
              : Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    const Spacer(),
                    Icon(Icons.near_me_outlined, size: 72, color: context.colors.primary),
                    const SizedBox(height: Space.xl),
                    Text(
                      l.allowLocationTitle,
                      style: context.text.headlineMedium,
                      textAlign: TextAlign.center,
                    ),
                    const SizedBox(height: Space.md),
                    Text(
                      l.allowLocationBody,
                      style: context.text.bodyLarge,
                      textAlign: TextAlign.center,
                    ),
                    const Spacer(),
                    PrimaryButton(
                      label: l.allowLocation,
                      icon: Icons.my_location,
                      onPressed: _busy ? null : _allowLocation,
                    ),
                    const SizedBox(height: Space.sm),
                    TextButton(
                      onPressed: _busy
                          ? null
                          : () {
                              s.useHolon();
                              s.finishOnboarding();
                            },
                      child: Text(l.notNow),
                    ),
                  ],
                ),
        ),
      ),
    );
  }
}
