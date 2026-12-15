import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;

import 'models.dart';

/// Why a request failed, so screens can say it in plain words.
enum ApiErrorKind { offline, server, notFound, signedOut }

class ApiException implements Exception {
  const ApiException(this.kind, [this.detail]);
  final ApiErrorKind kind;
  final String? detail;

  @override
  String toString() => 'ApiException($kind, $detail)';
}

/// Sends one request and decodes the JSON answer; failures become [ApiException]s.
Future<dynamic> sendRequest(Future<http.Response> Function() call, Duration timeout) async {
  http.Response r;
  try {
    r = await call().timeout(timeout);
  } on SocketException catch (e) {
    throw ApiException(ApiErrorKind.offline, e.message);
  } on TimeoutException {
    throw const ApiException(ApiErrorKind.offline, 'timeout');
  } on http.ClientException catch (e) {
    throw ApiException(ApiErrorKind.offline, e.message);
  }
  if (r.statusCode == 401) throw const ApiException(ApiErrorKind.signedOut);
  if (r.statusCode == 404) throw const ApiException(ApiErrorKind.notFound);
  if (r.statusCode >= 400) throw ApiException(ApiErrorKind.server, 'HTTP ${r.statusCode}');
  if (r.bodyBytes.isEmpty) return null; // e.g. 204 after a delete
  return jsonDecode(utf8.decode(r.bodyBytes));
}

/// Everything the app asks the price service. Screens depend on this, not on HTTP, so tests
/// and the demo mode can swap in [DemoPriceApi].
abstract interface class PriceApi {
  Future<List<Chain>> chains();
  Future<List<Store>> storesNear(Area area);
  Future<List<Product>> search(String query);
  Future<ProductDetail> productByBarcode(String code, Area area);
  Future<ProductDetail> product(int productId, Area area);
  Future<PriceHistory> history(int productId, int storeId, Set<int> clubs);
  Future<List<StoreTotal>> compare(List<ListEntry> items, Area area);
  Future<List<ClubSaving>> clubSavings(List<ListEntry> items, Area area);
  Future<List<Deal>> deals(Area area);

  /// Items on the list whose best price nearby fell since [since] (default: a week ago).
  Future<List<PriceAlert>> alerts(List<ListEntry> items, Area area, {DateTime? since});
}

class HttpPriceApi implements PriceApi {
  HttpPriceApi(this.baseUrl, {http.Client? client}) : _client = client ?? http.Client();

  final String baseUrl;
  final http.Client _client;
  static const _timeout = Duration(seconds: 40); // free hosts wake up slowly

  Uri _uri(String path, [Map<String, dynamic>? query]) =>
      Uri.parse('$baseUrl$path').replace(queryParameters: query);

  Future<dynamic> _send(Future<http.Response> Function() call) => sendRequest(call, _timeout);

  Future<dynamic> _get(String path, [Map<String, dynamic>? query]) =>
      _send(() => _client.get(_uri(path, query)));

  Future<dynamic> _post(String path, Map<String, dynamic> body) => _send(
    () => _client.post(
      _uri(path),
      headers: {'content-type': 'application/json'},
      body: jsonEncode(body),
    ),
  );

  Map<String, dynamic> _basket(List<ListEntry> items, Area area) => {
    'items': [
      for (final i in items) {'product_id': i.productId, 'qty': i.qty},
    ],
    'lat': area.lat,
    'lon': area.lon,
    'radius_km': area.radiusKm,
    'clubs': area.clubs.toList(),
    if (area.sectors.isNotEmpty) 'sectors': area.sectors,
  };

  @override
  Future<List<Chain>> chains() async => [
    for (final c in await _get('/chains') as List) Chain.fromJson(c),
  ];

  @override
  Future<List<Store>> storesNear(Area area) async => [
    for (final s in await _get('/stores/near', area.toQuery()) as List) Store.fromJson(s),
  ];

  @override
  Future<List<Product>> search(String query) async => [
    for (final p in await _get('/products/search', {'q': query}) as List) Product.fromJson(p),
  ];

  @override
  Future<ProductDetail> productByBarcode(String code, Area area) async =>
      ProductDetail.fromJson(await _get('/products/barcode/$code', area.toQuery()));

  @override
  Future<ProductDetail> product(int productId, Area area) async =>
      ProductDetail.fromJson(await _get('/products/$productId', area.toQuery()));

  @override
  Future<PriceHistory> history(int productId, int storeId, Set<int> clubs) async =>
      PriceHistory.fromJson(
        await _get('/products/$productId/history', {
          'store_id': '$storeId',
          'days': '90',
          if (clubs.isNotEmpty) 'clubs': [for (final c in clubs) '$c'],
        }),
      );

  @override
  Future<List<StoreTotal>> compare(List<ListEntry> items, Area area) async {
    final body = await _post('/compare', _basket(items, area)) as Map<String, dynamic>;
    return [for (final s in body['stores'] as List) StoreTotal.fromJson(s)];
  }

  @override
  Future<List<ClubSaving>> clubSavings(List<ListEntry> items, Area area) async => [
    for (final c in await _post('/clubs/savings', _basket(items, area)) as List)
      ClubSaving.fromJson(c),
  ];

  @override
  Future<List<Deal>> deals(Area area) async => [
    for (final d in await _get('/deals', area.toQuery()) as List) Deal.fromJson(d),
  ];

  @override
  Future<List<PriceAlert>> alerts(List<ListEntry> items, Area area, {DateTime? since}) async {
    if (items.isEmpty) return [];
    final body = _basket(items, area);
    if (since != null) body['since'] = since.toIso8601String().substring(0, 10);
    final r = await _post('/alerts', body) as Map<String, dynamic>;
    return [for (final a in r['alerts'] as List) PriceAlert.fromJson(a)];
  }
}
