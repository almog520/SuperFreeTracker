import 'package:material_ui/material_ui.dart';

import '../theme.dart';
import '../tokens.dart';

/// The standard card: rounded, tappable when [onTap] is set.
class AppCard extends StatelessWidget {
  const AppCard({super.key, required this.child, this.onTap, this.highlight = false});

  final Widget child;
  final VoidCallback? onTap;

  /// Marks the best option (e.g. the cheapest branch) with a primary outline.
  final bool highlight;

  @override
  Widget build(BuildContext context) {
    final radius = BorderRadius.circular(Corner.lg);
    return Card(
      shape: RoundedRectangleBorder(
        borderRadius: radius,
        side: highlight
            ? BorderSide(color: context.colors.primary, width: 2)
            : BorderSide.none,
      ),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Padding(padding: const EdgeInsets.all(Space.lg), child: child),
      ),
    );
  }
}

class SectionHeader extends StatelessWidget {
  const SectionHeader(this.title, {super.key});

  final String title;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(Space.lg, Space.xl, Space.lg, Space.sm),
      child: Semantics(
        header: true,
        child: Text(
          title,
          style: context.text.titleSmall?.copyWith(color: context.colors.primary),
        ),
      ),
    );
  }
}

/// A − 2 + control with 48 dp buttons.
class QtyStepper extends StatelessWidget {
  const QtyStepper({
    super.key,
    required this.qty,
    required this.onChanged,
    required this.lessLabel,
    required this.moreLabel,
  });

  final int qty;
  final ValueChanged<int> onChanged;
  final String lessLabel;
  final String moreLabel;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        IconButton(
          tooltip: lessLabel,
          onPressed: qty > 1 ? () => onChanged(qty - 1) : null,
          icon: const Icon(Icons.remove),
        ),
        SizedBox(
          width: 28,
          child: Text('$qty', textAlign: TextAlign.center, style: context.text.titleMedium),
        ),
        IconButton(
          tooltip: moreLabel,
          onPressed: qty < 99 ? () => onChanged(qty + 1) : null,
          icon: const Icon(Icons.add),
        ),
      ],
    );
  }
}
