import 'dart:convert';

import 'package:geolocator/geolocator.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../data/models.dart';

/// Holon's centre: the default point when location is off.
const holon = (lat: 32.0108, lon: 34.7800);

/// Where the phone is. An interface so tests and the demo don't need GPS.
abstract interface class LocationService {
  /// The current point, or null when the user refuses or location is off.
  Future<({double lat, double lon})?> current();
}

class GpsLocationService implements LocationService {
  /// Each call to the phone's location service gets a time limit: when Google's location
  /// service is broken it can stop answering, and the app must not wait forever.
  static const _quick = Duration(seconds: 5);

  @override
  Future<({double lat, double lon})?> current() async {
    try {
      if (!await Geolocator.isLocationServiceEnabled().timeout(_quick)) return null;
      var perm = await Geolocator.checkPermission().timeout(_quick);
      // No limit here: the user is reading the permission dialog.
      if (perm == LocationPermission.denied) perm = await Geolocator.requestPermission();
      if (perm == LocationPermission.denied || perm == LocationPermission.deniedForever) {
        return null;
      }
    } catch (_) {
      return null; // the location service didn't answer: use Holon
    }
    try {
      final p = await Geolocator.getCurrentPosition(
        locationSettings: const LocationSettings(
          accuracy: LocationAccuracy.medium,
          timeLimit: Duration(seconds: 8),
        ),
      ).timeout(const Duration(seconds: 10));
      return (lat: p.latitude, lon: p.longitude);
    } catch (_) {
      // No fix in time (indoors, emulator): the last known point is good enough for 5 km.
      try {
        final last = await Geolocator.getLastKnownPosition().timeout(_quick);
        return last == null ? null : (lat: last.latitude, lon: last.longitude);
      } catch (_) {
        return null;
      }
    }
  }
}

/// Language, theme, radius, location and clubs. Saved on the phone.
class Settings extends ChangeNotifier {
  Settings(this._prefs) {
    final p = _prefs;
    _language = p.getString('language') ?? '';
    _theme = ThemeMode.values.byName(p.getString('theme') ?? 'system');
    _radiusKm = p.getDouble('radius_km') ?? 5;
    _clubs = {...?p.getStringList('clubs')?.map(int.parse)};
    _lat = p.getDouble('lat') ?? holon.lat;
    _lon = p.getDouble('lon') ?? holon.lon;
    _usingGps = p.getBool('using_gps') ?? false;
    _onboarded = p.getBool('onboarded') ?? false;
    _includeDrugstores = p.getBool('include_drugstores') ?? true;
  }

  final SharedPreferences _prefs;
  late String _language;
  late ThemeMode _theme;
  late double _radiusKm;
  late Set<int> _clubs;
  late double _lat;
  late double _lon;
  late bool _usingGps;
  late bool _onboarded;
  late bool _includeDrugstores;

  /// '' follows the phone; else 'he' or 'en'.
  String get language => _language;
  Locale? get locale => _language.isEmpty ? null : Locale(_language);
  ThemeMode get theme => _theme;
  double get radiusKm => _radiusKm;
  Set<int> get clubs => Set.unmodifiable(_clubs);
  bool get usingGps => _usingGps;
  bool get onboarded => _onboarded;
  bool get includeDrugstores => _includeDrugstores;
  Area get area => Area(
    lat: _lat,
    lon: _lon,
    radiusKm: _radiusKm,
    clubs: _clubs,
    includeDrugstores: _includeDrugstores,
  );

  void setLanguage(String code) {
    _language = code;
    _prefs.setString('language', code);
    notifyListeners();
  }

  void setTheme(ThemeMode mode) {
    _theme = mode;
    _prefs.setString('theme', mode.name);
    notifyListeners();
  }

  void setRadius(double km) {
    _radiusKm = km;
    _prefs.setDouble('radius_km', km);
    notifyListeners();
  }

  void setIncludeDrugstores(bool on) {
    _includeDrugstores = on;
    _prefs.setBool('include_drugstores', on);
    notifyListeners();
  }

  void toggleClub(int id, bool on) {
    on ? _clubs.add(id) : _clubs.remove(id);
    _prefs.setStringList('clubs', [for (final c in _clubs) '$c']);
    notifyListeners();
  }

  /// Uses the phone's location; returns false (and keeps Holon) when it isn't allowed.
  Future<bool> useLocation(LocationService gps) async {
    final p = await gps.current();
    if (p == null) {
      useHolon();
      return false;
    }
    _lat = p.lat;
    _lon = p.lon;
    _usingGps = true;
    _save();
    return true;
  }

  void useHolon() {
    _lat = holon.lat;
    _lon = holon.lon;
    _usingGps = false;
    _save();
  }

  void finishOnboarding() {
    _onboarded = true;
    _prefs.setBool('onboarded', true);
    notifyListeners();
  }

  /// What follows the account to another phone (not the location).
  Map<String, dynamic> toSynced() => {
    'language': _language,
    'theme': _theme.name,
    'radius_km': _radiusKm,
    'clubs': [..._clubs]..sort(),
    'include_drugstores': _includeDrugstores,
  };

  /// Takes the account's saved settings; unknown or broken values keep what the phone has.
  void applySynced(Map<String, dynamic> j) {
    final lang = j['language'];
    if (lang is String && const ['', 'he', 'en'].contains(lang)) setLanguage(lang);
    final theme = ThemeMode.values.asNameMap()[j['theme']];
    if (theme != null) setTheme(theme);
    final r = j['radius_km'];
    if (r is num) setRadius(r.toDouble().clamp(1, 25));
    final drugstores = j['include_drugstores'];
    if (drugstores is bool) setIncludeDrugstores(drugstores);
    final clubs = j['clubs'];
    if (clubs is List) {
      _clubs = {
        for (final c in clubs)
          if (c is int) c,
      };
      _prefs.setStringList('clubs', [for (final c in _clubs) '$c']);
      notifyListeners();
    }
  }

  void _save() {
    _prefs
      ..setDouble('lat', _lat)
      ..setDouble('lon', _lon)
      ..setBool('using_gps', _usingGps);
    notifyListeners();
  }
}

/// The shopping list. Saved on the phone.
class ShoppingList extends ChangeNotifier {
  ShoppingList(this._prefs) {
    final raw = _prefs.getString('list');
    if (raw != null) {
      _items = [for (final j in jsonDecode(raw) as List) ListEntry.fromJson(j)];
    }
  }

  final SharedPreferences _prefs;
  List<ListEntry> _items = [];

  List<ListEntry> get items => List.unmodifiable(_items);
  bool contains(int productId) => _items.any((i) => i.productId == productId);

  void add(int productId, String nameHe) {
    final i = _items.indexWhere((e) => e.productId == productId);
    if (i >= 0) {
      _items[i] = _items[i].copyWith(qty: _items[i].qty + 1);
    } else {
      _items.add(ListEntry(productId: productId, nameHe: nameHe));
    }
    _save();
  }

  void setQty(int productId, int qty) {
    final i = _items.indexWhere((e) => e.productId == productId);
    if (i < 0) return;
    _items[i] = _items[i].copyWith(qty: qty);
    _save();
  }

  /// Removes an item; returns its place, so it can be put back (undo).
  (int, ListEntry)? remove(int productId) {
    final i = _items.indexWhere((e) => e.productId == productId);
    if (i < 0) return null;
    final e = _items.removeAt(i);
    _save();
    return (i, e);
  }

  void restore(int index, ListEntry entry) {
    _items.insert(index.clamp(0, _items.length), entry);
    _save();
  }

  /// The list as the account saves it.
  List<Map<String, dynamic>> toSynced() => [
    for (final i in _items.take(200))
      {'product_id': i.productId, 'name_he': i.nameHe, 'qty': i.qty.clamp(1, 99)},
  ];

  /// Replaces the list with the account's saved one.
  void applySynced(List<dynamic> items) {
    _items = [
      for (final j in items)
        if (j is Map && j['product_id'] is int)
          ListEntry(
            productId: j['product_id'] as int,
            nameHe: '${j['name_he'] ?? ''}',
            qty: ((j['qty'] as num?)?.toInt() ?? 1).clamp(1, 99),
          ),
    ];
    _save();
  }

  void _save() {
    _prefs.setString('list', jsonEncode([for (final i in _items) i.toJson()]));
    notifyListeners();
  }
}
