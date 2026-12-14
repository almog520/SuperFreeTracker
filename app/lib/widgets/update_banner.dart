import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../data/updates.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';

/// "A new version is ready" above the tab bar, with a one-tap install.
class UpdateBanner extends StatelessWidget {
  const UpdateBanner({super.key});

  @override
  Widget build(BuildContext context) {
    final u = context.watch<Updater>();
    final l = L10n.of(context);
    final show = switch (u.phase) {
      UpdatePhase.available || UpdatePhase.failed => !u.dismissed,
      UpdatePhase.downloading || UpdatePhase.installing => true,
      _ => false,
    };
    if (!show) return const SizedBox.shrink();
    final text = switch (u.phase) {
      UpdatePhase.downloading => l.updateDownloading(u.progress.toString()),
      UpdatePhase.installing => l.updateInstalling,
      UpdatePhase.failed => l.updateFailed,
      _ => l.updateAvailable,
    };
    return Material(
      key: const Key('update-banner'),
      color: context.colors.primaryContainer,
      child: Padding(
        padding: const EdgeInsets.fromLTRB(Space.lg, Space.sm, Space.sm, Space.sm),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              children: [
                Icon(Icons.system_update, color: context.colors.onPrimaryContainer),
                const SizedBox(width: Space.md),
                Expanded(
                  child: Text(
                    text,
                    style: context.text.bodyMedium?.copyWith(
                      color: context.colors.onPrimaryContainer,
                    ),
                  ),
                ),
                if (u.phase == UpdatePhase.available || u.phase == UpdatePhase.failed) ...[
                  TextButton(
                    key: const Key('update-now'),
                    onPressed: u.install,
                    child: Text(u.phase == UpdatePhase.failed ? l.retry : l.updateNow),
                  ),
                  IconButton(
                    tooltip: MaterialLocalizations.of(context).closeButtonTooltip,
                    icon: const Icon(Icons.close),
                    onPressed: u.dismiss,
                  ),
                ],
              ],
            ),
            if (u.phase == UpdatePhase.downloading)
              Padding(
                padding: const EdgeInsets.only(top: Space.sm, right: Space.sm),
                child: LinearProgressIndicator(value: u.progress / 100),
              ),
          ],
        ),
      ),
    );
  }
}
