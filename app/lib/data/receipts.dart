import 'dart:convert';

import 'package:http/http.dart' as http;

import 'api.dart';
import 'models.dart';

/// One word the phone's text reader found: its box on the photo (pixels) and its text.
class OcrWord {
  const OcrWord(this.left, this.top, this.right, this.bottom, this.text);
  final double left, top, right, bottom;
  final String text;

  List<Object> toJson() => [
    left,
    top,
    right,
    bottom,
    text.length > 64 ? text.substring(0, 64) : text,
  ];
}

/// One reading of a photo: its text lines, each a list of words.
typedef OcrPass = List<List<OcrWord>>;

/// The readings of one photo. A long receipt can take several photos, top to bottom.
typedef OcrPhoto = List<OcrPass>;

/// Reads the text on a receipt photo, on the phone. Returns one or more readings.
abstract interface class ReceiptReader {
  Future<OcrPhoto> read(String imagePath);
}

/// Where a receipt's photos come from.
enum PhotoFrom { camera, scanner, gallery }

/// Takes, scans or picks a receipt; returns the image files, top to bottom (a long receipt
/// can be scanned in parts), or none if the user cancelled.
abstract interface class PhotoSource {
  Future<List<String>> get(PhotoFrom from);
}

enum LineMatch {
  /// A product whose shelf price at this store equals the printed price.
  price,

  /// A product, but its price there differs (or is unknown).
  product,

  /// Nothing found: the user should pick the product or remove the line.
  none,
}

class ReceiptOption {
  const ReceiptOption({required this.productId, required this.name, this.code, this.shelfPrice});

  factory ReceiptOption.fromJson(Map<String, dynamic> j) => ReceiptOption(
    productId: j['product_id'] as int,
    name: j['name'] as String? ?? '',
    code: j['code'] as String?,
    shelfPrice: j['shelf_price'] as int?,
  );

  final int productId;
  final String name;
  final String? code;
  final int? shelfPrice;
}

/// A line of a receipt: an item, or a discount (negative amount) on the item above it.
class ReceiptLine {
  const ReceiptLine({
    required this.kind,
    required this.amount,
    this.code,
    this.productId,
    this.name,
    this.weightKg,
    this.unitPrice,
    this.shelfPrice,
    this.match,
    this.options = const [],
    this.qty,
    this.checkAmount = false,
  });

  factory ReceiptLine.fromJson(Map<String, dynamic> j) => ReceiptLine(
    kind: j['kind'] as String,
    amount: (j['amount'] as int?) ?? 0,
    code: j['code'] as String?,
    productId: j['product_id'] as int?,
    name: j['name'] as String?,
    weightKg: (j['weight_kg'] as num?)?.toDouble(),
    unitPrice: j['unit_price'] as int?,
    shelfPrice: j['shelf_price'] as int?,
    match: switch (j['match']) {
      'price' => LineMatch.price,
      'product' => LineMatch.product,
      'none' => LineMatch.none,
      _ => null,
    },
    options: [for (final o in (j['options'] as List? ?? const [])) ReceiptOption.fromJson(o)],
    qty: (j['qty'] as num?)?.toDouble(),
    // the amount wasn't readable: filled in by the service (a repeated item, the shelf
    // price) or not at all
    checkAmount: j['amount'] == null || j['estimated'] == true,
  );

  final String kind;
  final int amount; // agorot; negative for a discount
  final String? code;
  final int? productId;
  final String? name;
  final double? weightKg;
  final int? unitPrice;
  final int? shelfPrice;
  final LineMatch? match;
  final List<ReceiptOption> options;
  final double? qty;

  /// The amount couldn't be read on the photo: the user should check it.
  final bool checkAmount;

  bool get isDiscount => kind == 'discount';

  /// The user chose this product for the line.
  ReceiptLine withProduct(int id, String productName, {int? shelf}) => ReceiptLine(
    kind: kind,
    amount: amount,
    code: code,
    productId: id,
    name: productName,
    weightKg: weightKg,
    unitPrice: unitPrice,
    shelfPrice: shelf,
    match: LineMatch.product,
    options: options,
    qty: qty,
    checkAmount: checkAmount,
  );

  ReceiptLine withAmount(int value) => ReceiptLine(
    kind: kind,
    amount: value,
    code: code,
    productId: productId,
    name: name,
    weightKg: weightKg,
    unitPrice: unitPrice,
    shelfPrice: shelfPrice,
    match: match,
    options: options,
    qty: qty,
  );

  Map<String, dynamic> toSave() => {
    'kind': kind,
    'amount': amount,
    if (productId != null) 'product_id': productId,
    if (code != null && RegExp(r'^\d{1,14}$').hasMatch(code!)) 'code': code,
    if (productId == null && name != null) 'name': name,
    if (weightKg != null) 'weight_kg': weightKg,
    if (unitPrice != null) 'unit_price': unitPrice,
    if (qty != null) 'qty': qty,
  };
}

/// A branch a receipt may come from.
class ReceiptStore {
  const ReceiptStore({
    required this.id,
    required this.chainNameEn,
    required this.chainNameHe,
    required this.name,
    this.city,
    this.matches = 0,
  });

  factory ReceiptStore.fromJson(Map<String, dynamic> j) => ReceiptStore(
    id: j['store_id'] as int,
    chainNameEn: j['chain_name_en'] as String? ?? '',
    chainNameHe: j['chain_name_he'] as String? ?? '',
    name: j['name'] as String? ?? '',
    city: j['city'] as String?,
    matches: j['matches'] as int? ?? 0,
  );

  final int id;
  final String chainNameEn;
  final String chainNameHe;
  final String name;
  final String? city;

  /// How many lines' printed prices match this branch's shelf prices.
  final int matches;
}

/// What the service made of a receipt reading.
class ReceiptScan {
  const ReceiptScan({
    required this.date,
    required this.datePrinted,
    required this.lines,
    this.time,
    this.total,
    this.store,
    this.stores = const [],
  });

  factory ReceiptScan.fromJson(Map<String, dynamic> j) => ReceiptScan(
    date: DateTime.parse(j['date'] as String),
    datePrinted: j['date_printed'] as bool? ?? false,
    time: j['time'] as String?,
    total: j['total'] as int?,
    store: j['store'] == null ? null : ReceiptStore.fromJson(j['store']),
    stores: [for (final s in (j['stores'] as List? ?? const [])) ReceiptStore.fromJson(s)],
    lines: [for (final l in (j['lines'] as List? ?? const [])) ReceiptLine.fromJson(l)],
  );

  final DateTime date;
  final bool datePrinted;
  final String? time;
  final int? total;
  final ReceiptStore? store;
  final List<ReceiptStore> stores;
  final List<ReceiptLine> lines;
}

/// A saved receipt (the list), with its lines when opened.
class SavedReceipt {
  const SavedReceipt({
    required this.id,
    required this.date,
    required this.items,
    required this.sum,
    this.time,
    this.total,
    this.storeName,
    this.chainNameEn,
    this.chainNameHe,
    this.lines = const [],
  });

  factory SavedReceipt.fromJson(Map<String, dynamic> j) => SavedReceipt(
    id: j['receipt_id'] as int,
    date: DateTime.parse(j['date'] as String),
    time: j['time'] as String?,
    total: j['total'] as int?,
    storeName: j['store_name'] as String?,
    chainNameEn: j['chain_name_en'] as String?,
    chainNameHe: j['chain_name_he'] as String?,
    items: j['items'] as int? ?? 0,
    sum: j['sum'] as int? ?? 0,
    lines: [for (final l in (j['lines'] as List? ?? const [])) ReceiptLine.fromJson(l)],
  );

  final int id;
  final DateTime date;
  final String? time;
  final int? total;
  final String? storeName;
  final String? chainNameEn;
  final String? chainNameHe;
  final int items;
  final int sum;
  final List<ReceiptLine> lines;

  /// What was paid: the printed total, else the lines' sum.
  int get paid => total ?? sum;
}

/// The signed-in receipt calls.
abstract interface class ReceiptApi {
  /// What is on a receipt, from its photos' readings (top to bottom).
  Future<ReceiptScan> read(List<OcrPhoto> photos, Area area, {int? storeId, DateTime? date});

  /// Saves the checked lines; [reading] (what the phone read) is kept with the receipt so it
  /// can be read again when the reader improves.
  Future<SavedReceipt> save({
    required DateTime date,
    required List<ReceiptLine> lines,
    int? storeId,
    String? time,
    int? total,
    List<OcrPhoto>? reading,
  });
  Future<List<SavedReceipt>> list();
  Future<SavedReceipt> get(int id);
  Future<void> delete(int id);
}

String _day(DateTime d) =>
    '${d.year.toString().padLeft(4, '0')}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';

class HttpReceiptApi implements ReceiptApi {
  HttpReceiptApi(this.baseUrl, this.token, {http.Client? client})
    : _client = client ?? http.Client();

  final String baseUrl;
  final Future<String> Function() token;
  final http.Client _client;
  static const _timeout = Duration(seconds: 60); // a free host may be waking up

  Future<dynamic> _call(String method, String path, [Object? body]) async {
    final h = {'authorization': 'Bearer ${await token()}', 'content-type': 'application/json'};
    final uri = Uri.parse('$baseUrl$path');
    return sendRequest(() {
      final req = http.Request(method, uri)..headers.addAll(h);
      if (body != null) req.body = jsonEncode(body);
      return _client.send(req).then(http.Response.fromStream);
    }, _timeout);
  }

  static List<Object> _photosJson(List<OcrPhoto> photos) => [
    for (final photo in photos.take(3))
      [
        for (final p in photo.take(4))
          [
            for (final line in p.take(2000)) [for (final w in line.take(60)) w.toJson()],
          ],
      ],
  ];

  @override
  Future<ReceiptScan> read(List<OcrPhoto> photos, Area area, {int? storeId, DateTime? date}) async {
    final j = await _call('POST', '/me/receipts/read', {
      'photos': _photosJson(photos),
      'lat': area.lat,
      'lon': area.lon,
      'radius_km': area.radiusKm < 10 ? 10 : area.radiusKm,
      'store_id': ?storeId,
      if (date != null) 'date': _day(date),
    });
    return ReceiptScan.fromJson(j as Map<String, dynamic>);
  }

  @override
  Future<SavedReceipt> save({
    required DateTime date,
    required List<ReceiptLine> lines,
    int? storeId,
    String? time,
    int? total,
    List<OcrPhoto>? reading,
  }) async {
    final j = await _call('POST', '/me/receipts', {
      if (reading != null && reading.isNotEmpty) 'reading': _photosJson(reading),
      'date': _day(date),
      'lines': [for (final l in lines) l.toSave()],
      'store_id': ?storeId,
      'time': ?time,
      'total': ?total,
    });
    return SavedReceipt.fromJson(j as Map<String, dynamic>);
  }

  @override
  Future<List<SavedReceipt>> list() async => [
    for (final r in await _call('GET', '/me/receipts') as List) SavedReceipt.fromJson(r),
  ];

  @override
  Future<SavedReceipt> get(int id) async =>
      SavedReceipt.fromJson(await _call('GET', '/me/receipts/$id') as Map<String, dynamic>);

  @override
  Future<void> delete(int id) async => _call('DELETE', '/me/receipts/$id');
}
