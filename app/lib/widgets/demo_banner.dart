import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../design/components.dart';
import '../l10n/app_localizations.dart';

/// Whether the app runs on sample data (no API address was built in).
class DemoMode {
  const DemoMode(this.on);
  final bool on;
}

class DemoBanner extends StatelessWidget {
  const DemoBanner({super.key});

  @override
  Widget build(BuildContext context) {
    if (!context.watch<DemoMode>().on) return const SizedBox.shrink();
    return Container(
      width: double.infinity,
      color: context.sft.warningContainer,
      padding: const EdgeInsets.symmetric(horizontal: Space.lg, vertical: Space.sm),
      child: Text(
        L10n.of(context).demoBanner,
        style: context.text.bodySmall?.copyWith(color: context.sft.onWarningContainer),
      ),
    );
  }
}
