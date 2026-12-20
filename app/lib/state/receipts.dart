import 'package:flutter/foundation.dart';

import '../data/models.dart';
import '../data/receipts.dart';

/// What the receipt screens need; tests pass fakes. [api] is null when there is no service
/// (the demo), where receipts can't be scanned.
class ReceiptTools {
  const ReceiptTools({required this.api, required this.reader, required this.photos});

  final ReceiptApi? api;
  final ReceiptReader reader;
  final PhotoSource photos;
}

enum ReviewStep {
  /// The phone is reading the photo.
  reading,

  /// The service is lining up the words and finding the products.
  matching,
  ready,

  /// The phone found no text, or the service found no items.
  nothing,
  failed,
  saving,
  saved,
}

/// One receipt from photo to saved: the reading, the user's fixes, and the save.
class ReceiptReview extends ChangeNotifier {
  ReceiptReview({required this.api, required this.reader, required this.area});

  final ReceiptApi api;
  final ReceiptReader reader;
  final Area area;

  ReviewStep _step = ReviewStep.reading;
  Object? _error;
  List<OcrPhoto> _photos = const [];
  bool _storePicked = false; // the user chose the store: keep it when a photo is added
  ReceiptScan? _scan;
  List<ReceiptLine> _lines = const [];
  DateTime? _date;
  ReceiptStore? _store;
  bool _edited = false;
  SavedReceipt? _saved;

  ReviewStep get step => _step;
  Object? get error => _error;
  ReceiptScan? get scan => _scan;
  List<ReceiptLine> get lines => List.unmodifiable(_lines);
  DateTime? get date => _date;
  ReceiptStore? get store => _store;
  SavedReceipt? get saved => _saved;

  /// The user changed a line; changing the store would undo that, so the screen asks first.
  bool get edited => _edited;

  /// What the lines add up to (discounts are negative).
  int get sum => _lines.fold(0, (s, l) => s + l.amount);

  /// The printed total, when the reader found one.
  int? get total => _scan?.total;

  /// The lines add up to the printed total (to the agora), so nothing was missed.
  bool get adds => total != null && total == sum;

  int get unmatched => _lines.where((l) => !l.isDiscount && l.productId == null).length;

  /// Lines whose amount couldn't be read on the photo.
  int get toCheck => _lines.where((l) => l.checkAmount).length;

  /// How many photos of this receipt were read.
  int get photos => _photos.length;

  /// Reads the photos (a long receipt's parts, top to bottom) on the phone, then asks the
  /// service what is on them.
  Future<void> start(List<String> imagePaths) async {
    _set(ReviewStep.reading);
    final List<OcrPhoto> photos;
    try {
      photos = await _readAll(imagePaths);
    } catch (e) {
      _fail(e);
      return;
    }
    if (photos.isEmpty) {
      _set(ReviewStep.nothing);
      return;
    }
    _photos = photos;
    await _match();
  }

  /// A long receipt: reads photos of the rest of it and matches all the photos together.
  /// False when nothing could be read on the new photos (the receipt stays as it was).
  Future<bool> addPhoto(List<String> imagePaths) async {
    final before = _step;
    _set(ReviewStep.reading);
    List<OcrPhoto> photos;
    try {
      photos = await _readAll(imagePaths);
    } catch (_) {
      photos = const [];
    }
    if (photos.isEmpty) {
      _set(before);
      return false;
    }
    _photos = [..._photos, ...photos].take(maxPhotos).toList();
    await _match(storeId: _storePicked ? _store?.id : null, date: _storePicked ? _date : null);
    return true;
  }

  /// The service reads up to this many photos of one receipt.
  static const maxPhotos = 3;

  /// Room for more photos of this receipt.
  bool get canAddPhoto => _photos.length < maxPhotos;

  /// The photos with something on them, in order. Every photo is read (and so deleted),
  /// also when an earlier one fails.
  Future<List<OcrPhoto>> _readAll(List<String> paths) async {
    final photos = <OcrPhoto>[];
    Object? error;
    for (final path in paths) {
      try {
        final photo = await reader.read(path);
        if (photo.any((p) => p.isNotEmpty)) photos.add(photo);
      } catch (e) {
        error ??= e;
      }
    }
    if (photos.isEmpty && error != null) throw error;
    return photos;
  }

  /// The photo was read, so a failed match can be tried again without a new photo.
  bool get canRetry => _photos.isNotEmpty;

  /// Tries the matching again (the reading is kept).
  Future<void> retry() => canRetry ? _match(storeId: _store?.id, date: _date) : Future.value();

  /// The receipt is from another branch: match its codes and prices there.
  Future<void> changeStore(ReceiptStore s) {
    _storePicked = true;
    return _match(storeId: s.id, date: _date);
  }

  /// The date printed was misread (or missing): keep the lines, change only the date.
  void setDate(DateTime d) {
    _date = d;
    notifyListeners();
  }

  void replaceLine(int i, ReceiptLine line) {
    _lines = [..._lines]..[i] = line;
    _edited = true;
    notifyListeners();
  }

  ReceiptLine removeLine(int i) {
    final gone = _lines[i];
    _lines = [..._lines]..removeAt(i);
    _edited = true;
    notifyListeners();
    return gone;
  }

  void insertLine(int i, ReceiptLine line) {
    _lines = [..._lines]..insert(i.clamp(0, _lines.length), line);
    notifyListeners();
  }

  Future<void> _match({int? storeId, DateTime? date}) async {
    _set(ReviewStep.matching);
    try {
      final s = await api.read(_photos, area, storeId: storeId, date: date);
      _scan = s;
      _lines = s.lines;
      _date = date ?? s.date;
      _store = s.store;
      _edited = false;
      _set(s.lines.isEmpty ? ReviewStep.nothing : ReviewStep.ready);
    } catch (e) {
      _fail(e);
    }
  }

  /// Saves the receipt to the account; true when it worked.
  Future<bool> save() async {
    if (_step != ReviewStep.ready || _lines.isEmpty) return false;
    _set(ReviewStep.saving);
    try {
      _saved = await api.save(
        date: _date ?? DateTime.now(),
        lines: _lines,
        storeId: _store?.id,
        time: _scan?.time,
        total: _scan?.total,
        reading: _photos,
      );
      _set(ReviewStep.saved);
      return true;
    } catch (e) {
      _error = e;
      _set(ReviewStep.ready);
      return false;
    }
  }

  void _fail(Object e) {
    _error = e;
    _set(ReviewStep.failed);
  }

  void _set(ReviewStep s) {
    if (s != ReviewStep.ready) _error = s == ReviewStep.failed ? _error : null;
    _step = s;
    notifyListeners();
  }

  /// A failed save leaves an error to show once; the screen clears it after showing.
  void clearError() => _error = null;
}
