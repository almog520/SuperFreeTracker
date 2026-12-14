/// Spacing, sizes and corner radii. Every screen uses these, never raw numbers.
abstract final class Space {
  static const double xs = 4;
  static const double sm = 8;
  static const double md = 12;
  static const double lg = 16;
  static const double xl = 24;
  static const double xxl = 32;
}

abstract final class Corner {
  static const double sm = 8;
  static const double md = 12;
  static const double lg = 20;
}

/// Material's minimum tap target, from the plan's UI checklist.
const double minTapTarget = 48;
