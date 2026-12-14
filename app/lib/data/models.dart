/// Plain data from the API. Money is in agorot (790 = ₪7.90).
library;

String _s(Object? v) => v?.toString() ?? '';
int _i(Object? v) => (v as num?)?.toInt() ?? 0;
double _d(Object? v) => (v as num?)?.toDouble() ?? 0;
DateTime? _date(Object? v) => v == null ? null : DateTime.parse(v as String);

class Club {
  const Club({
    required this.id,
    required this.chain,
    required this.kind,
    required this.nameHe,
    required this.nameEn,
    required this.isPublic,
    this.joinInfoHe,
    this.joinInfoEn,
  });

  factory Club.fromJson(Map<String, dynamic> j, String chain) => Club(
    id: _i(j['club_id']),
    chain: chain,
    kind: _s(j['kind']),
    nameHe: _s(j['name_he']),
    nameEn: _s(j['name_en']),
    isPublic: j['is_public'] as bool? ?? true,
    joinInfoHe: j['join_info_he'] as String?,
    joinInfoEn: j['join_info_en'] as String?,
  );

  final int id;
  final String chain;
  final String kind; // club | credit_card
  final String nameHe;
  final String nameEn;
  final bool isPublic;
  final String? joinInfoHe;
  final String? joinInfoEn;
}

class Chain {
  const Chain({required this.key, required this.nameEn, required this.nameHe, required this.clubs});

  factory Chain.fromJson(Map<String, dynamic> j) {
    final key = _s(j['chain']);
    return Chain(
      key: key,
      nameEn: _s(j['name_en']),
      nameHe: _s(j['name_he']),
      clubs: [for (final c in (j['clubs'] as List? ?? [])) Club.fromJson(c, key)],
    );
  }

  final String key;
  final String nameEn;
  final String nameHe;
  final List<Club> clubs;
}

class Store {
  const Store({
    required this.id,
    required this.chain,
    required this.chainNameEn,
    required this.chainNameHe,
    required this.name,
    required this.distanceKm,
    this.address,
    this.city,
    this.pricesDate,
    this.sector = 'supermarket',
  });

  factory Store.fromJson(Map<String, dynamic> j) => Store(
    id: _i(j['store_id']),
    chain: _s(j['chain']),
    chainNameEn: _s(j['chain_name_en']),
    chainNameHe: _s(j['chain_name_he']),
    name: _s(j['name']),
    address: j['address'] as String?,
    city: j['city'] as String?,
    distanceKm: _d(j['distance_km']),
    pricesDate: _date(j['prices_date']),
    sector: j['sector'] as String? ?? 'supermarket',
  );

  final int id;
  final String chain;
  final String chainNameEn;
  final String chainNameHe;
  final String name;
  final String? address;
  final String? city;
  final double distanceKm;
  final DateTime? pricesDate;

  /// 'supermarket' or 'pharmacy' (a drugstore such as Super-Pharm).
  final String sector;
  bool get isPharmacy => sector == 'pharmacy';
}

class Product {
  const Product({
    required this.id,
    required this.nameHe,
    this.barcode,
    this.manufacturer,
    this.quantity,
    this.unit,
  });

  factory Product.fromJson(Map<String, dynamic> j) => Product(
    id: _i(j['product_id']),
    nameHe: _s(j['name_he']),
    barcode: j['barcode'] as String?,
    manufacturer: j['manufacturer'] as String?,
    quantity: (j['quantity'] as num?)?.toDouble(),
    unit: j['unit'] as String?,
  );

  final int id;
  final String nameHe;
  final String? barcode;
  final String? manufacturer;
  final double? quantity;
  final String? unit;
}

class StorePrice {
  const StorePrice({
    required this.store,
    required this.price,
    required this.regular,
    required this.verdict,
    this.dealPrice,
    this.dealMinQty,
    this.dealText,
  });

  factory StorePrice.fromJson(Map<String, dynamic> j) => StorePrice(
    store: Store.fromJson(j),
    price: _i(j['price']),
    regular: _i(j['regular_price']),
    dealPrice: (j['deal_price'] as num?)?.toInt(),
    dealMinQty: (j['deal_min_qty'] as num?)?.toDouble(),
    dealText: j['deal_text'] as String?,
    verdict: _s(j['verdict']).isEmpty ? 'unknown' : _s(j['verdict']),
  );

  final Store store;
  final int price;
  final int regular;
  final int? dealPrice;
  final double? dealMinQty;
  final String? dealText;
  final String verdict;
}

class ProductDetail {
  const ProductDetail({required this.product, required this.prices});

  factory ProductDetail.fromJson(Map<String, dynamic> j) => ProductDetail(
    product: Product.fromJson(j),
    prices: [for (final p in (j['prices'] as List? ?? [])) StorePrice.fromJson(p)],
  );

  final Product product;
  final List<StorePrice> prices;
}

class PricePeriod {
  const PricePeriod({required this.price, required this.from, this.to});

  factory PricePeriod.fromJson(Map<String, dynamic> j) => PricePeriod(
    price: _i(j['price']),
    from: DateTime.parse(j['valid_from'] as String),
    to: _date(j['valid_to']),
  );

  final int price;
  final DateTime from;
  final DateTime? to; // null: still the price today
}

class PriceHistory {
  const PriceHistory({
    required this.periods,
    required this.verdict,
    this.min,
    this.max,
    this.median,
    this.currentPrice,
  });

  factory PriceHistory.fromJson(Map<String, dynamic> j) {
    final stats = j['last_30_days'] as Map<String, dynamic>?;
    final current = j['current'] as Map<String, dynamic>?;
    return PriceHistory(
      periods: [for (final p in (j['periods'] as List? ?? [])) PricePeriod.fromJson(p)],
      min: (stats?['min'] as num?)?.toInt(),
      max: (stats?['max'] as num?)?.toInt(),
      median: (stats?['median'] as num?)?.toInt(),
      currentPrice: (current?['price'] as num?)?.toInt(),
      verdict: _s(j['verdict']).isEmpty ? 'unknown' : _s(j['verdict']),
    );
  }

  final List<PricePeriod> periods;
  final int? min;
  final int? max;
  final int? median;
  final int? currentPrice;
  final String verdict;
}

class BasketLine {
  const BasketLine({
    required this.productId,
    required this.nameHe,
    required this.qty,
    required this.total,
    required this.price,
    required this.regular,
    this.dealText,
  });

  factory BasketLine.fromJson(Map<String, dynamic> j) => BasketLine(
    productId: _i(j['product_id']),
    nameHe: _s(j['name_he']),
    qty: _d(j['qty']),
    total: _i(j['total']),
    price: _i(j['price']),
    regular: _i(j['regular_price']),
    dealText: j['deal_text'] as String?,
  );

  final int productId;
  final String nameHe;
  final double qty;
  final int total;
  final int price;
  final int regular;
  final String? dealText;
}

class StoreTotal {
  const StoreTotal({
    required this.store,
    required this.total,
    required this.regularTotal,
    required this.saving,
    required this.itemsFound,
    required this.missing,
    required this.lines,
  });

  factory StoreTotal.fromJson(Map<String, dynamic> j) => StoreTotal(
    store: Store.fromJson(j),
    total: _i(j['total']),
    regularTotal: _i(j['regular_total']),
    saving: _i(j['saving']),
    itemsFound: _i(j['items_found']),
    missing: [for (final m in (j['items_missing'] as List? ?? [])) _i(m)],
    lines: [for (final l in (j['lines'] as List? ?? [])) BasketLine.fromJson(l)],
  );

  final Store store;
  final int total;
  final int regularTotal;
  final int saving;
  final int itemsFound;
  final List<int> missing;
  final List<BasketLine> lines;
}

class ClubSaving {
  const ClubSaving({
    required this.clubId,
    required this.chain,
    required this.nameHe,
    required this.nameEn,
    required this.kind,
    required this.saving,
    this.joinInfoHe,
    this.joinInfoEn,
  });

  factory ClubSaving.fromJson(Map<String, dynamic> j) => ClubSaving(
    clubId: _i(j['club_id']),
    chain: _s(j['chain']),
    nameHe: _s(j['name_he']),
    nameEn: _s(j['name_en']),
    kind: _s(j['kind']),
    saving: _i(j['saving']),
    joinInfoHe: j['join_info_he'] as String?,
    joinInfoEn: j['join_info_en'] as String?,
  );

  final int clubId;
  final String chain;
  final String nameHe;
  final String nameEn;
  final String kind;
  final int saving;
  final String? joinInfoHe;
  final String? joinInfoEn;
}

class Deal {
  const Deal({
    required this.product,
    required this.store,
    required this.regularPrice,
    required this.dealPrice,
    required this.kind,
    required this.savingPct,
    required this.verdict,
    this.minQty = 1,
    this.text,
  });

  factory Deal.fromJson(Map<String, dynamic> j) => Deal(
    product: Product.fromJson(j['product'] as Map<String, dynamic>),
    store: Store.fromJson(j['store'] as Map<String, dynamic>),
    regularPrice: _i(j['regular_price']),
    dealPrice: _i(j['deal_price']),
    minQty: _d(j['min_qty']),
    kind: _s(j['kind']),
    text: j['promotion_text'] as String?,
    savingPct: _d(j['saving_pct']),
    verdict: _s(j['verdict']).isEmpty ? 'unknown' : _s(j['verdict']),
  );

  final Product product;
  final Store store;
  final int regularPrice;
  final int dealPrice;
  final double minQty;
  final String kind; // promotion | price_drop
  final String? text;
  final double savingPct;
  final String verdict;
}

/// Where and as whom to search: the shopper's point, radius and clubs.
class Area {
  const Area({
    required this.lat,
    required this.lon,
    required this.radiusKm,
    this.clubs = const {},
    this.includeDrugstores = true,
  });

  final double lat;
  final double lon;
  final double radiusKm;
  final Set<int> clubs;

  /// False leaves drugstores (Super-Pharm) out of comparisons, deals and nearby branches.
  /// A scanned product still shows its price everywhere.
  final bool includeDrugstores;

  /// Kinds of chain to ask the API for; empty means all.
  List<String> get sectors => includeDrugstores ? const [] : const ['supermarket'];

  Map<String, dynamic> toQuery() => {
    'lat': '$lat',
    'lon': '$lon',
    'radius_km': '$radiusKm',
    if (clubs.isNotEmpty) 'clubs': [for (final c in clubs) '$c'],
    if (sectors.isNotEmpty) 'sector': sectors,
  };
}

/// An item on the shopping list.
class ListEntry {
  const ListEntry({required this.productId, required this.nameHe, this.qty = 1});

  factory ListEntry.fromJson(Map<String, dynamic> j) =>
      ListEntry(productId: _i(j['id']), nameHe: _s(j['name']), qty: _i(j['qty']));

  final int productId;
  final String nameHe;
  final int qty;

  ListEntry copyWith({int? qty}) =>
      ListEntry(productId: productId, nameHe: nameHe, qty: qty ?? this.qty);

  Map<String, dynamic> toJson() => {'id': productId, 'name': nameHe, 'qty': qty};
}

/// A list item that got cheaper near the shopper (POST /alerts): today's best price nearby
/// against the best regular price nearby a few days ago.
class PriceAlert {
  const PriceAlert({
    required this.product,
    required this.store,
    required this.kind,
    required this.price,
    required this.wasPrice,
    required this.dropPct,
    this.regularPrice,
    this.dealText,
    this.verdict = 'unknown',
  });

  factory PriceAlert.fromJson(Map<String, dynamic> j) => PriceAlert(
    product: Product.fromJson(j['product'] as Map<String, dynamic>),
    store: Store.fromJson(j['store'] as Map<String, dynamic>),
    kind: _s(j['kind']),
    price: _i(j['price']),
    regularPrice: (j['regular_price'] as num?)?.toInt(),
    wasPrice: _i(j['was_price']),
    dropPct: _d(j['drop_pct']),
    dealText: j['deal_text'] as String?,
    verdict: _s(j['verdict']).isEmpty ? 'unknown' : _s(j['verdict']),
  );

  final Product product;
  final Store store;
  final String kind; // deal | price_drop
  final int price;
  final int? regularPrice;
  final int wasPrice;
  final double dropPct;
  final String? dealText;
  final String verdict;

  int get saving => wasPrice - price;

  /// The same drop at the same price is shown and notified once; a further drop is new.
  String get key => '${product.id}:${store.id}:$price';
}
