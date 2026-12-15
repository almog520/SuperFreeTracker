import 'dart:io';
import 'dart:isolate';

import 'package:google_mlkit_text_recognition/google_mlkit_text_recognition.dart';
import 'package:image/image.dart' as img;
import 'package:image_picker/image_picker.dart';

import 'receipts.dart';

/// Reads a receipt with Google's on-device text reader (free, offline): once as taken, and
/// once more from a high-contrast copy, so the service can vote between the two readings.
/// The photo never leaves the phone; only the words and their boxes do.
class MlKitReceiptReader implements ReceiptReader {
  @override
  Future<List<OcrPass>> read(String imagePath) async {
    final recognizer = TextRecognizer(script: TextRecognitionScript.latin);
    final passes = <OcrPass>[];
    String? enhanced;
    try {
      passes.add(await _pass(recognizer, imagePath));
      enhanced = await Isolate.run(() => _enhance(imagePath));
      if (enhanced != null) passes.add(await _pass(recognizer, enhanced));
    } finally {
      await recognizer.close();
      // Nothing of the receipt stays on the phone after reading.
      for (final p in [imagePath, ?enhanced]) {
        try {
          await File(p).delete();
        } on FileSystemException {
          // A gallery original we may not delete; the picker's copy is in the cache anyway.
        }
      }
    }
    return passes.where((p) => p.isNotEmpty).toList();
  }

  static Future<OcrPass> _pass(TextRecognizer r, String path) async {
    final text = await r.processImage(InputImage.fromFilePath(path));
    return [
      for (final block in text.blocks)
        for (final line in block.lines)
          [
            for (final e in line.elements)
              OcrWord(
                e.boundingBox.left,
                e.boundingBox.top,
                e.boundingBox.right,
                e.boundingBox.bottom,
                e.text,
              ),
          ],
    ];
  }
}

/// A gray, stretched-contrast, upright copy of the photo next to it; null if it can't be read.
String? _enhance(String path) {
  final src = img.decodeImage(File(path).readAsBytesSync());
  if (src == null) return null;
  var out = img.bakeOrientation(src);
  out = img.grayscale(out);
  out = img.normalize(out, min: 0, max: 255);
  out = img.adjustColor(out, contrast: 1.4);
  final dst = '$path.enhanced.jpg';
  File(dst).writeAsBytesSync(img.encodeJpg(out, quality: 92));
  return dst;
}

/// The phone's camera app, or its gallery.
class PickerPhotoSource implements PhotoSource {
  final _picker = ImagePicker();

  @override
  Future<String?> take() async =>
      (await _picker.pickImage(source: ImageSource.camera, requestFullMetadata: false))?.path;

  @override
  Future<String?> pick() async =>
      (await _picker.pickImage(source: ImageSource.gallery, requestFullMetadata: false))?.path;
}
