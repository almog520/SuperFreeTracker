import 'api.dart';
import 'models.dart';

/// Fixed sample data with the real API's shapes. Used by tests, and by the app until it is
/// connected to the hosted API (a banner says so). [failWith] makes every call fail, to test
/// error states.
class DemoPriceApi implements PriceApi {
  DemoPriceApi({this.delay = Duration.zero, this.failWith});

  final Duration delay;
  ApiErrorKind? failWith;

  static final today = DateTime(2026, 12, 14);

  static const chainsData = [
    Chain(
      key: 'shufersal',
      nameEn: 'Shufersal',
      nameHe: 'שופרסל',
      clubs: [
        Club(
          id: 1,
          chain: 'shufersal',
          kind: 'credit_card',
          nameHe: 'כרטיס האשראי של שופרסל',
          nameEn: 'Shufersal credit card',
          isPublic: true,
        ),
      ],
    ),
    Chain(key: 'rami-levy', nameEn: 'Rami Levy', nameHe: 'רמי לוי', clubs: []),
    Chain(
      key: 'tiv-taam',
      nameEn: 'Tiv Taam',
      nameHe: 'טיב טעם',
      clubs: [
        Club(
          id: 2,
          chain: 'tiv-taam',
          kind: 'club',
          nameHe: 'מועדון טיב טעם',
          nameEn: 'Tiv Taam club',
          isPublic: true,
        ),
      ],
    ),
  ];

  static final storesData = [
    Store(
      id: 11,
      chain: 'shufersal',
      chainNameEn: 'Shufersal',
      chainNameHe: 'שופרסל',
      name: 'שופרסל דיל חולון',
      address: 'סוקולוב 50',
      city: 'חולון',
      distanceKm: 0.4,
      pricesDate: today,
    ),
    Store(
      id: 12,
      chain: 'rami-levy',
      chainNameEn: 'Rami Levy',
      chainNameHe: 'רמי לוי',
      name: 'רמי לוי חולון',
      address: 'המרכבה 1',
      city: 'חולון',
      distanceKm: 1.2,
      pricesDate: today,
    ),
    Store(
      id: 13,
      chain: 'tiv-taam',
      chainNameEn: 'Tiv Taam',
      chainNameHe: 'טיב טעם',
      name: 'טיב טעם בת ים',
      address: 'יוספטל 90',
      city: 'בת ים',
      distanceKm: 2.5,
      pricesDate: today,
    ),
  ];

  static const productsData = [
    Product(id: 1, nameHe: 'חלב 3% 1 ליטר', barcode: '7290000000015', manufacturer: 'תנובה'),
    Product(id: 2, nameHe: 'לחם אחיד פרוס', barcode: '7290000000022', manufacturer: 'אנג\'ל'),
    Product(id: 3, nameHe: 'ביצים L תריסר', barcode: '7290000000039'),
    Product(id: 4, nameHe: 'קולה 1.5 ליטר', barcode: '7290000000046'),
    Product(id: 5, nameHe: 'קפה נמס 200 גרם', barcode: '7290000000053', manufacturer: 'עלית'),
    Product(id: 6, nameHe: 'חומוס 400 גרם', barcode: '7290000000060'),
  ];

  /// product -> store -> regular price (agorot); missing = not sold there.
  static const regular = {
    1: {11: 690, 12: 650, 13: 750},
    2: {11: 1000, 12: 890, 13: 1050},
    3: {11: 1290, 12: 1190},
    4: {11: 890, 12: 790, 13: 800},
    5: {11: 2990, 12: 2790, 13: 3190},
    6: {11: 990, 12: 850, 13: 1090},
  };

  /// (product, store) -> (deal price, club id or null, text, verdict)
  static const dealsData = {
    (2, 11): (900, null, '2 ב-18', 'great'),
    (3, 11): (990, 1, 'ביצים באשראי שופרסל', 'real'),
    (4, 13): (500, 2, 'קולה למועדון', 'great'),
    (5, 11): (2790, null, 'קפה במבצע', 'fake'),
  };

  /// product -> (store, price now, best price nearby a week ago, kind, deal text)
  static const alertsData = {
    1: (12, 650, 690, 'price_drop', null),
    6: (12, 850, 990, 'price_drop', null),
    2: (11, 900, 1000, 'deal', '2 ב-18'),
  };

  Future<T> _run<T>(T Function() f) async {
    if (delay > Duration.zero) await Future<void>.delayed(delay);
    final fail = failWith;
    if (fail != null) throw ApiException(fail);
    return f();
  }

  Store _store(int id) => storesData.firstWhere((s) => s.id == id);
  List<Store> _near(Area area) => [
    for (final s in storesData)
      if (s.distanceKm <= area.radiusKm) s,
  ];

  (int, String?, String) _price(int product, int store, Set<int> clubs) {
    final reg = regular[product]![store]!;
    final d = dealsData[(product, store)];
    if (d != null && (d.$2 == null || clubs.contains(d.$2)) && d.$1 < reg) {
      return (d.$1, d.$3, d.$4);
    }
    return (reg, null, product == 1 && store == 11 ? 'real' : 'normal');
  }

  @override
  Future<List<Chain>> chains() => _run(() => chainsData);

  @override
  Future<List<Store>> storesNear(Area area) => _run(() => _near(area));

  @override
  Future<List<Product>> search(String query) => _run(() {
    final q = query.trim();
    return [
      for (final p in productsData)
        if (p.nameHe.contains(q) || p.barcode == q) p,
    ];
  });

  @override
  Future<ProductDetail> productByBarcode(String code, Area area) => _run(() {
    final p = productsData.where((p) => p.barcode == code).firstOrNull;
    if (p == null) throw const ApiException(ApiErrorKind.notFound);
    return _detail(p, area);
  });

  @override
  Future<ProductDetail> product(int productId, Area area) =>
      _run(() => _detail(productsData.firstWhere((p) => p.id == productId), area));

  ProductDetail _detail(Product p, Area area) {
    final prices = <StorePrice>[];
    for (final s in _near(area)) {
      final reg = regular[p.id]![s.id];
      if (reg == null) continue;
      final (price, text, verdict) = _price(p.id, s.id, area.clubs);
      prices.add(
        StorePrice(
          store: s,
          price: price,
          regular: reg,
          dealPrice: text == null ? null : price,
          dealText: text,
          verdict: verdict,
        ),
      );
    }
    prices.sort((a, b) => a.price.compareTo(b.price));
    return ProductDetail(product: p, prices: prices);
  }

  @override
  Future<PriceHistory> history(int productId, int storeId, Set<int> clubs) => _run(() {
    final reg = regular[productId]![storeId]!;
    final (price, _, verdict) = _price(productId, storeId, clubs);
    final d = today;
    return PriceHistory(
      periods: [
        PricePeriod(
          price: reg + 100,
          from: d.subtract(const Duration(days: 60)),
          to: d.subtract(const Duration(days: 30)),
        ),
        PricePeriod(
          price: reg + 50,
          from: d.subtract(const Duration(days: 30)),
          to: d.subtract(const Duration(days: 10)),
        ),
        PricePeriod(price: reg, from: d.subtract(const Duration(days: 10))),
      ],
      min: reg,
      max: reg + 50,
      median: reg + 50,
      currentPrice: price,
      verdict: verdict,
    );
  });

  @override
  Future<List<StoreTotal>> compare(List<ListEntry> items, Area area) => _run(() {
    final out = <StoreTotal>[];
    for (final s in _near(area)) {
      final lines = <BasketLine>[];
      final missing = <int>[];
      for (final i in items) {
        final reg = regular[i.productId]?[s.id];
        if (reg == null) {
          missing.add(i.productId);
          continue;
        }
        final (price, text, _) = _price(i.productId, s.id, area.clubs);
        lines.add(
          BasketLine(
            productId: i.productId,
            nameHe: i.nameHe,
            qty: i.qty.toDouble(),
            total: price * i.qty,
            price: price,
            regular: reg,
            dealText: text,
          ),
        );
      }
      if (lines.isEmpty) continue;
      final total = lines.fold(0, (a, l) => a + l.total);
      final regTotal = lines.fold(0, (a, l) => a + (l.regular * l.qty).round());
      out.add(
        StoreTotal(
          store: s,
          total: total,
          regularTotal: regTotal,
          saving: regTotal - total,
          itemsFound: lines.length,
          missing: missing,
          lines: lines,
        ),
      );
    }
    out.sort((a, b) {
      final m = a.missing.length.compareTo(b.missing.length);
      return m != 0 ? m : a.total.compareTo(b.total);
    });
    return out;
  });

  @override
  Future<List<ClubSaving>> clubSavings(List<ListEntry> items, Area area) => _run(() {
    final out = <ClubSaving>[];
    for (final chain in chainsData) {
      for (final club in chain.clubs) {
        if (area.clubs.contains(club.id)) continue;
        var saving = 0;
        for (final s in _near(area).where((s) => s.chain == chain.key)) {
          for (final i in items) {
            final d = dealsData[(i.productId, s.id)];
            final reg = regular[i.productId]?[s.id];
            if (d != null && d.$2 == club.id && reg != null) saving += (reg - d.$1) * i.qty;
          }
        }
        if (saving > 0) {
          out.add(
            ClubSaving(
              clubId: club.id,
              chain: chain.key,
              nameHe: club.nameHe,
              nameEn: club.nameEn,
              kind: club.kind,
              saving: saving,
            ),
          );
        }
      }
    }
    return out;
  });

  @override
  Future<List<Deal>> deals(Area area) => _run(() {
    final out = <Deal>[];
    dealsData.forEach((key, d) {
      final (pid, sid) = key;
      if (d.$4 == 'fake' || (d.$2 != null && !area.clubs.contains(d.$2))) return;
      final store = _store(sid);
      if (store.distanceKm > area.radiusKm) return;
      final reg = regular[pid]![sid]!;
      out.add(
        Deal(
          product: productsData.firstWhere((p) => p.id == pid),
          store: store,
          regularPrice: reg,
          dealPrice: d.$1,
          kind: 'promotion',
          text: d.$3,
          savingPct: ((1 - d.$1 / reg) * 1000).round() / 10,
          verdict: d.$4,
        ),
      );
    });
    out.sort((a, b) => b.savingPct.compareTo(a.savingPct));
    return out;
  });

  @override
  Future<List<PriceAlert>> alerts(List<ListEntry> items, Area area, {DateTime? since}) => _run(() {
    final near = {for (final s in _near(area)) s.id};
    return [
      for (final i in items)
        if (alertsData[i.productId] case final a? when near.contains(a.$1))
          PriceAlert(
            product: productsData.firstWhere((p) => p.id == i.productId),
            store: _store(a.$1),
            kind: a.$4,
            price: a.$2,
            regularPrice: regular[i.productId]![a.$1],
            wasPrice: a.$3,
            dropPct: ((a.$3 - a.$2) * 1000 / a.$3).round() / 10,
            dealText: a.$5,
            verdict: 'real',
          ),
    ]..sort((a, b) => b.dropPct.compareTo(a.dropPct));
  });
}
