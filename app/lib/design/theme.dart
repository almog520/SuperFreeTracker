import 'package:material_ui/material_ui.dart';

import 'tokens.dart';

/// Brand seed: a fresh-produce green. Material 3 derives every other color from it.
const Color brandSeed = Color(0xFF0E7C5A);

/// Colors with a meaning beyond Material's roles: savings and deal verdicts.
@immutable
class SftColors extends ThemeExtension<SftColors> {
  const SftColors({
    required this.saving,
    required this.onSaving,
    required this.savingContainer,
    required this.onSavingContainer,
    required this.warning,
    required this.warningContainer,
    required this.onWarningContainer,
  });

  /// Money saved, great and real deals. Always green, as the plan asks.
  final Color saving;
  final Color onSaving;
  final Color savingContainer;
  final Color onSavingContainer;

  /// Not enough data, missing items.
  final Color warning;
  final Color warningContainer;
  final Color onWarningContainer;

  static const light = SftColors(
    saving: Color(0xFF1B7A3E),
    onSaving: Color(0xFFFFFFFF),
    savingContainer: Color(0xFFC9EFD2),
    onSavingContainer: Color(0xFF00210C),
    warning: Color(0xFF8A5100),
    warningContainer: Color(0xFFFFDDB8),
    onWarningContainer: Color(0xFF2C1600),
  );

  static const dark = SftColors(
    saving: Color(0xFF8BD8A0),
    onSaving: Color(0xFF00391A),
    savingContainer: Color(0xFF005228),
    onSavingContainer: Color(0xFFA6F4BA),
    warning: Color(0xFFFFB960),
    warningContainer: Color(0xFF693C00),
    onWarningContainer: Color(0xFFFFDDB8),
  );

  @override
  SftColors copyWith() => this;

  @override
  SftColors lerp(SftColors? other, double t) => t < 0.5 ? this : (other ?? this);
}

extension SftThemeX on BuildContext {
  SftColors get sft => Theme.of(this).extension<SftColors>()!;
  ColorScheme get colors => Theme.of(this).colorScheme;
  TextTheme get text => Theme.of(this).textTheme;
}

/// Heebo reads well in Hebrew and English (SIL Open Font License, assets/fonts/OFL.txt).
const appFont = 'Heebo';

ThemeData buildTheme(Brightness brightness) {
  final scheme = ColorScheme.fromSeed(seedColor: brandSeed, brightness: brightness);
  final base = ThemeData(
    colorScheme: scheme,
    useMaterial3: true,
    brightness: brightness,
    fontFamily: appFont,
  );
  final shape = RoundedRectangleBorder(borderRadius: BorderRadius.circular(Corner.md));
  const buttonSize = Size(minTapTarget, minTapTarget);
  return base.copyWith(
    extensions: [brightness == Brightness.light ? SftColors.light : SftColors.dark],
    visualDensity: VisualDensity.standard,
    materialTapTargetSize: MaterialTapTargetSize.padded,
    appBarTheme: AppBarTheme(
      centerTitle: false,
      backgroundColor: scheme.surface,
      foregroundColor: scheme.onSurface,
      scrolledUnderElevation: 2,
    ),
    cardTheme: CardThemeData(
      elevation: 0,
      margin: EdgeInsets.zero,
      color: scheme.surfaceContainerLow,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(Corner.lg)),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(minimumSize: buttonSize, shape: shape),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(minimumSize: buttonSize, shape: shape),
    ),
    textButtonTheme: TextButtonThemeData(
      style: TextButton.styleFrom(minimumSize: buttonSize, shape: shape),
    ),
    iconButtonTheme: IconButtonThemeData(style: IconButton.styleFrom(minimumSize: buttonSize)),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: scheme.surfaceContainerHighest,
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(Corner.lg),
        borderSide: BorderSide.none,
      ),
      contentPadding: const EdgeInsets.symmetric(horizontal: Space.lg, vertical: Space.md),
    ),
    chipTheme: base.chipTheme.copyWith(
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(Corner.sm)),
    ),
    snackBarTheme: const SnackBarThemeData(behavior: SnackBarBehavior.floating),
    navigationBarTheme: NavigationBarThemeData(
      indicatorColor: scheme.secondaryContainer,
      labelBehavior: NavigationDestinationLabelBehavior.alwaysShow,
    ),
  );
}
