import 'package:material_ui/material_ui.dart';

import '../../l10n/app_localizations.dart';
import '../money.dart';
import '../theme.dart';
import '../tokens.dart';

/// A price, big and easy to compare. With [regular] above [price], the regular price is shown
/// struck through and the price turns green.
class PriceText extends StatelessWidget {
  const PriceText({super.key, required this.price, this.regular, this.large = false});

  final int price;
  final int? regular;
  final bool large;

  @override
  Widget build(BuildContext context) {
    final discounted = regular != null && regular! > price;
    final style = (large ? context.text.headlineMedium : context.text.titleLarge)?.copyWith(
      fontWeight: FontWeight.w700,
      color: discounted ? context.sft.saving : context.colors.onSurface,
      fontFeatures: const [FontFeature.tabularFigures()],
    );
    return Column(
      crossAxisAlignment: CrossAxisAlignment.end,
      mainAxisSize: MainAxisSize.min,
      children: [
        Text(formatPrice(context, price), style: style),
        if (discounted)
          Text(
            formatPrice(context, regular!),
            style: context.text.bodyMedium?.copyWith(
              decoration: TextDecoration.lineThrough,
              color: context.colors.onSurfaceVariant,
            ),
          ),
      ],
    );
  }
}

/// A small green pill: a saving amount or percent.
class SavingBadge extends StatelessWidget {
  const SavingBadge({super.key, required this.label});

  final String label;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: Space.sm, vertical: Space.xs),
      decoration: BoxDecoration(
        color: context.sft.savingContainer,
        borderRadius: BorderRadius.circular(Corner.sm),
      ),
      child: Text(
        label,
        style: context.text.labelLarge?.copyWith(
          color: context.sft.onSavingContainer,
          fontWeight: FontWeight.w600,
        ),
      ),
    );
  }
}

/// Is the deal real? One of: great, real, normal, fake, unknown (from the API).
class VerdictBanner extends StatelessWidget {
  const VerdictBanner({super.key, required this.verdict});

  final String verdict;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final c = context.colors;
    final s = context.sft;
    final (IconData icon, String text, Color bg, Color fg) = switch (verdict) {
      'great' => (Icons.verified, l.verdictGreat, s.savingContainer, s.onSavingContainer),
      'real' => (Icons.check_circle_outline, l.verdictReal, s.savingContainer, s.onSavingContainer),
      'fake' => (Icons.report_outlined, l.verdictFake, c.errorContainer, c.onErrorContainer),
      'normal' => (Icons.info_outline, l.verdictNormal, c.surfaceContainerHighest, c.onSurface),
      _ => (Icons.hourglass_empty, l.verdictUnknown, s.warningContainer, s.onWarningContainer),
    };
    return Semantics(
      container: true,
      label: text,
      child: Container(
        width: double.infinity,
        padding: const EdgeInsets.all(Space.lg),
        decoration: BoxDecoration(color: bg, borderRadius: BorderRadius.circular(Corner.lg)),
        child: Row(
          children: [
            Icon(icon, color: fg),
            const SizedBox(width: Space.md),
            Expanded(
              child: Text(
                text,
                style: context.text.titleMedium?.copyWith(color: fg, fontWeight: FontWeight.w600),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
