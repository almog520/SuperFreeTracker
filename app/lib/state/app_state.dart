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
  @override
  Future<({double lat, double lon})?> current() async {
    if (!await Geolocator.isLocationServiceEnabled()) return null;
    var perm = await Geolocator.checkPermission();
    if (perm == LocationPermission.denied) perm = await Geolocator.requestPermission();
    if (perm == LocationPermission.denied || perm == LocationPermission.deniedForever) return null;
    try {
      final p = await Geolocator.getCurrentPosition(
        locationSettings: const LocationSettings(
          accuracy: LocationAccuracy.medium,
          timeLimit: Duration(seconds: 15),
        ),
      );
      return (lat: p.latitude, lon: p.longitude);
    } catch (_) {
      // No fix in time (indoors, emulator): the last known point is good enough for 5 km.
      final last = await Geolocator.getLastKnownPosition();
      return last == null ? null : (lat: last.latitude, lon: last.longitude);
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

  /// '' follows the phone; else 'he' or 'en'.
  String get language => _language;
  Locale? get locale => _language.isEmpty ? null : Locale(_language);
  ThemeMode get theme => _theme;
  double get radiusKm => _radiusKm;
  Set<int> get clubs => Set.unmodifiable(_clubs);
  bool get usingGps => _usingGps;
  bool get onboarded => _onboarded;
  Area get area => Area(lat: _lat, lon: _lon, radiusKm: _radiusKm, clubs: _clubs);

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

  void _save() {
    _prefs.setString('list', jsonEncode([for (final i in _items) i.toJson()]));
    notifyListeners();
  }
}
