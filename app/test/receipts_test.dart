import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:material_ui/material_ui.dart';
import 'package:superfreetracker/data/models.dart';
import 'package:superfreetracker/data/receipts.dart';

import 'helpers.dart';

/// Takes a photo from the receipt panel and waits for the review.
Future<void> scanOne(WidgetTester tester) async {
  await tester.tap(find.byKey(const Key('receipt-camera')));
  await tester.pumpAndSettle();
}

/// Opens a line's editor, scrolling to it first.
Future<void> editLine(WidgetTester tester, int i) async {
  await tester.ensureVisible(find.byKey(Key('line-$i')));
  await tester.pumpAndSettle();
  await tester.tap(find.byKey(Key('line-$i')));
  await tester.pumpAndSettle();
}

void main() {
  group('receipt mode', () {
    testWidgets('the demo says receipts need the online app', (tester) async {
      await pumpApp(tester);
      await openReceipts(tester, en);
      expect(find.text(en.receiptDemo), findsOneWidget);
      expect(find.byKey(const Key('receipt-camera')), findsNothing);
    });

    testWidgets('signed out: the button opens Settings to sign in', (tester) async {
      await pumpApp(tester, auth: FakeAuth(), receipts: fakeReceipts());
      await openReceipts(tester, en);
      expect(find.text(en.receiptSignInTitle), findsOneWidget);
      await tester.tap(find.byKey(const Key('receipt-sign-in')));
      await tester.pumpAndSettle();
      expect(find.text(en.signInGoogle), findsOneWidget);
    });

    testWidgets('a cancelled photo stays on the panel', (tester) async {
      final api = FakeReceiptApi();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api, photos: FakePhotos(null)),
      );
      await openReceipts(tester, en);
      await scanOne(tester);
      expect(find.text(en.receiptReviewTitle), findsNothing);
      expect(api.reads, isEmpty);
    });
  });

  group('review', () {
    testWidgets('shows the store, date, total check and lines', (tester) async {
      await pumpApp(tester, auth: FakeAuth(saved: true), receipts: fakeReceipts());
      await openReceipts(tester, en);
      await scanOne(tester);

      expect(find.text(en.receiptReviewTitle), findsOneWidget);
      expect(find.text('Shufersal'), findsOneWidget);
      expect(find.text('19:47'), findsOneWidget);
      expect(find.text(en.receiptTotalOk('₪29.11')), findsOneWidget);
      expect(find.text('חלב 3% 1 ליטר'), findsOneWidget);
      expect(find.text(en.lineMatchPrice), findsWidgets);
      expect(find.text(en.discount), findsOneWidget);
      expect(find.textContaining('0.9 kg'), findsOneWidget);
      expect(find.byKey(const Key('unmatched-note')), findsOneWidget);
      expect(find.text(en.receiptItemCount(4)), findsOneWidget);
    });

    testWidgets('choosing a suggestion fixes an unrecognized item, then it saves', (tester) async {
      final api = FakeReceiptApi();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api),
      );
      await openReceipts(tester, en);
      await scanOne(tester);

      await editLine(tester, 4);
      await tester.ensureVisible(find.byKey(const Key('option-4')));
      await tester.tap(find.byKey(const Key('option-4')));
      await tester.pumpAndSettle();
      await tester.ensureVisible(find.byKey(const Key('line-done')));
      await tester.tap(find.byKey(const Key('line-done')));
      await tester.pumpAndSettle();

      expect(find.byKey(const Key('unmatched-note')), findsNothing);
      expect(find.text('קפה נמס 200 גרם'), findsOneWidget);

      await tester.tap(find.byKey(const Key('save-receipt')));
      await tester.pumpAndSettle();
      expect(api.lastSaved, hasLength(5));
      expect(api.lastReading, hasLength(1)); // what the phone read, kept with the receipt
      expect(api.lastSaved!.last.productId, 4);
      // The saved receipt opens.
      expect(find.text(en.receiptPaid), findsOneWidget);
      expect(find.byKey(const Key('receipt-paid')), findsOneWidget);
    });

    testWidgets('editing the price paid changes the sum check', (tester) async {
      await pumpApp(tester, auth: FakeAuth(saved: true), receipts: fakeReceipts());
      await openReceipts(tester, en);
      await scanOne(tester);

      await editLine(tester, 0);
      await tester.enterText(find.byKey(const Key('line-amount')), '7.90');
      await tester.ensureVisible(find.byKey(const Key('line-done')));
      await tester.tap(find.byKey(const Key('line-done')));
      await tester.pumpAndSettle();
      expect(find.text(en.receiptTotalOff('₪30.11', '₪29.11')), findsOneWidget);
    });

    testWidgets('a price that was not clear in the photo is flagged until it is checked', (
      tester,
    ) async {
      final api = FakeReceiptApi();
      api.scan = (_) {
        final s = sampleScan();
        return ReceiptScan(
          date: s.date,
          datePrinted: s.datePrinted,
          time: s.time,
          total: s.total,
          store: s.store,
          stores: s.stores,
          lines: [
            ReceiptLine.fromJson({
              'kind': 'item',
              'amount': 690,
              'estimated': true,
              'code': '7290000000015',
              'product_id': 1,
              'name': 'חלב 3% 1 ליטר',
              'shelf_price': 690,
              'match': 'price',
            }),
            ...s.lines.skip(1),
          ],
        );
      };
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api),
      );
      await openReceipts(tester, en);
      await scanOne(tester);
      expect(find.byKey(const Key('check-note')), findsOneWidget);
      expect(find.text(en.receiptCheckPrices(1)), findsOneWidget);
      expect(find.textContaining(en.lineCheckPrice), findsOneWidget);

      await editLine(tester, 0);
      await tester.enterText(find.byKey(const Key('line-amount')), '6.90');
      await tester.ensureVisible(find.byKey(const Key('line-done')));
      await tester.tap(find.byKey(const Key('line-done')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('check-note')), findsNothing);
      expect(find.textContaining(en.lineCheckPrice), findsNothing);
    });

    testWidgets('removing a line can be undone', (tester) async {
      await pumpApp(tester, auth: FakeAuth(saved: true), receipts: fakeReceipts());
      await openReceipts(tester, en);
      await scanOne(tester);

      await editLine(tester, 4);
      await tester.ensureVisible(find.byKey(const Key('line-remove')));
      await tester.tap(find.byKey(const Key('line-remove')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('unmatched-note')), findsNothing);
      expect(find.text(en.receiptItemCount(3)), findsOneWidget);

      await tester.tap(find.text(en.undo));
      await tester.pumpAndSettle();
      expect(find.text(en.receiptItemCount(4)), findsOneWidget);
    });

    testWidgets('a second photo of a long receipt is read with the first', (tester) async {
      final api = FakeReceiptApi();
      final photos = FakePhotos();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api, photos: photos),
      );
      await openReceipts(tester, en);
      await scanOne(tester);

      await tester.scrollUntilVisible(
        find.byKey(const Key('add-photo')),
        300,
        scrollable: find.byType(Scrollable).last,
      );
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('add-photo')));
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('add-photo-camera')));
      await tester.pumpAndSettle();
      expect(api.photoCounts, [1, 2]);
      expect(photos.sources, [PhotoFrom.camera, PhotoFrom.camera]);
      expect(find.textContaining(en.photoCount(2)), findsOneWidget);

      await tester.tap(find.byKey(const Key('save-receipt')));
      await tester.pumpAndSettle();
      expect(api.lastReading, hasLength(2));
    });

    testWidgets(
      'a receipt scanned as a document in three parts is read as one, with no room for more',
      (tester) async {
        final api = FakeReceiptApi();
        await pumpApp(
          tester,
          auth: FakeAuth(saved: true),
          receipts: fakeReceipts(
            api: api,
            photos: FakePhotos()..paths = ['/top.jpg', '/middle.jpg', '/bottom.jpg'],
          ),
        );
        await openReceipts(tester, en);
        await tester.tap(find.byKey(const Key('receipt-scan')));
        await tester.pumpAndSettle();
        expect(api.photoCounts, [3]);
        await tester.scrollUntilVisible(
          find.byKey(const Key('line-3')),
          300,
          scrollable: find.byType(Scrollable).last,
        );
        await tester.pumpAndSettle();
        expect(find.byKey(const Key('add-photo')), findsNothing);
      },
    );

    testWidgets('an unreadable second photo keeps the receipt as it was', (tester) async {
      final api = FakeReceiptApi();
      final reader = FakeReader();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api, reader: reader),
      );
      await openReceipts(tester, en);
      await scanOne(tester);
      reader.empty = true;
      await tester.scrollUntilVisible(
        find.byKey(const Key('add-photo')),
        300,
        scrollable: find.byType(Scrollable).last,
      );
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('add-photo')));
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('add-photo-camera')));
      await tester.pumpAndSettle();
      expect(find.text(en.photoUnreadable), findsOneWidget);
      expect(api.photoCounts, [1]);
      expect(find.text('Shufersal'), findsOneWidget);
    });

    testWidgets('changing the store matches the receipt there', (tester) async {
      final api = FakeReceiptApi();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api),
      );
      await openReceipts(tester, en);
      await scanOne(tester);

      await tester.tap(
        find.descendant(of: find.byKey(const Key('receipt-store')), matching: find.text(en.change)),
      );
      await tester.pumpAndSettle();
      expect(find.text(en.pickStoreTitle), findsOneWidget);
      await tester.tap(find.byKey(const Key('store-2')));
      await tester.pumpAndSettle();
      expect(api.reads, [null, 2]);
      expect(find.text('Tiv Taam'), findsOneWidget);
    });

    testWidgets('a photo with no text says so and offers another', (tester) async {
      final api = FakeReceiptApi();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api, reader: FakeReader(empty: true)),
      );
      await openReceipts(tester, en);
      await scanOne(tester);
      expect(find.text(en.receiptNothingTitle), findsOneWidget);
      expect(api.reads, isEmpty);
      await tester.tap(find.text(en.retakePhoto));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('receipt-camera')), findsOneWidget);
    });

    testWidgets('a service error can be retried without a new photo', (tester) async {
      final api = FakeReceiptApi()..error = Exception('down');
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api),
      );
      await openReceipts(tester, en);
      await scanOne(tester);
      expect(find.text(en.errorServer), findsOneWidget);
      api.error = null;
      await tester.tap(find.text(en.retry));
      await tester.pumpAndSettle();
      expect(find.text('Shufersal'), findsOneWidget);
      expect(api.reads, hasLength(2));
    });

    testWidgets('works in Hebrew, right to left', (tester) async {
      await pumpApp(tester, language: 'he', auth: FakeAuth(saved: true), receipts: fakeReceipts());
      await openReceipts(tester, he);
      await scanOne(tester);
      expect(find.text(he.receiptReviewTitle), findsOneWidget);
      expect(find.text('שופרסל'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });
  });

  group('my receipts', () {
    testWidgets('empty, then a saved one opens and can be deleted', (tester) async {
      final api = FakeReceiptApi();
      await pumpApp(
        tester,
        auth: FakeAuth(saved: true),
        receipts: fakeReceipts(api: api),
      );
      await openReceipts(tester, en);
      await tester.ensureVisible(find.byKey(const Key('my-receipts')));
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('my-receipts')));
      await tester.pumpAndSettle();
      expect(find.text(en.receiptsEmptyTitle), findsOneWidget);
      await tester.tap(find.text(en.scanReceipt));
      await tester.pumpAndSettle();

      await api.save(date: DateTime(2026, 12, 13), lines: sampleScan().lines, storeId: 1);
      await tester.tap(find.byKey(const Key('my-receipts')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('receipt-1')), findsOneWidget);
      expect(find.text('₪29.11'), findsOneWidget);

      await tester.tap(find.byKey(const Key('receipt-1')));
      await tester.pumpAndSettle();
      expect(find.text('לחם אחיד פרוס'), findsOneWidget);
      await tester.tap(find.byKey(const Key('delete-receipt')));
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('confirm-delete')));
      await tester.pumpAndSettle();
      expect(api.saved, isEmpty);
      expect(find.text(en.receiptsEmptyTitle), findsOneWidget);
    });
  });

  group('HttpReceiptApi', () {
    test('sends the words and the area, and reads the answer', () async {
      late Map<String, dynamic> sent;
      late http.BaseRequest req;
      final client = MockClient((r) async {
        req = r;
        sent = jsonDecode(r.body);
        return http.Response(
          jsonEncode({
            'date': '2026-12-13',
            'date_printed': true,
            'time': '19:47',
            'total': 690,
            'sum': 690,
            'store': {
              'store_id': 1,
              'chain_name_en': 'Shufersal',
              'chain_name_he': 'שופרסל',
              'name': 'x',
            },
            'stores': [
              {
                'store_id': 1,
                'chain_name_en': 'Shufersal',
                'chain_name_he': 'שופרסל',
                'name': 'x',
                'matches': 1,
              },
            ],
            'lines': [
              {
                'kind': 'item',
                'code': '7290000000015',
                'product_id': 9,
                'name': 'חלב',
                'amount': 690,
                'shelf_price': 690,
                'match': 'price',
                'options': [],
              },
            ],
          }),
          200,
          headers: {'content-type': 'application/json; charset=utf-8'},
        );
      });
      final api = HttpReceiptApi('https://x', () async => 'tok', client: client);
      final got = await api.read(
        [
          [
            [
              [const OcrWord(1, 2, 3, 4, '12.90')],
            ],
          ],
        ],
        const Area(lat: 32, lon: 34.7, radiusKm: 5),
        storeId: 1,
      );
      expect(req.url.path, '/me/receipts/read');
      expect(req.headers['authorization'], 'Bearer tok');
      expect(sent['photos'], [
        [
          [
            [
              [1.0, 2.0, 3.0, 4.0, '12.90'],
            ],
          ],
        ],
      ]);
      expect(sent['radius_km'], 10);
      expect(sent['store_id'], 1);
      expect(got.store!.chainNameHe, 'שופרסל');
      expect(got.lines.single.match, LineMatch.price);
      expect(got.stores.single.matches, 1);
    });

    test('delete accepts an empty answer', () async {
      final client = MockClient((r) async => http.Response('', 204));
      final api = HttpReceiptApi('https://x', () async => 'tok', client: client);
      await api.delete(3);
    });

    test('a line keeps only what the service accepts', () {
      const unknown = ReceiptLine(kind: 'item', amount: 10, code: '12a', name: 'שקית');
      expect(unknown.toSave(), {'kind': 'item', 'amount': 10, 'name': 'שקית'});
      final chosen = unknown.withProduct(4, 'קפה');
      expect(chosen.toSave(), {'kind': 'item', 'amount': 10, 'product_id': 4});
    });
  });
}
