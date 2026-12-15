import 'package:material_ui/material_ui.dart';
import 'package:mobile_scanner/mobile_scanner.dart';
import 'package:provider/provider.dart';

import '../design/components.dart';
import '../l10n/app_localizations.dart';
import 'product_screen.dart';
import 'receipt_screens.dart';

/// Builds the camera view; calls [onCode] with each barcode it reads. Tests pass a fake.
typedef ScannerBuilder = Widget Function(BuildContext context, ValueChanged<String> onCode);

Widget cameraScanner(BuildContext context, ValueChanged<String> onCode) =>
    _CameraScanner(onCode: onCode);

class _CameraScanner extends StatefulWidget {
  const _CameraScanner({required this.onCode});

  final ValueChanged<String> onCode;

  @override
  State<_CameraScanner> createState() => _CameraScannerState();
}

class _CameraScannerState extends State<_CameraScanner> {
  final _controller = MobileScannerController(
    formats: const [
      BarcodeFormat.ean13,
      BarcodeFormat.ean8,
      BarcodeFormat.upcA,
      BarcodeFormat.upcE,
    ],
    detectionSpeed: DetectionSpeed.noDuplicates,
  );

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    return MobileScanner(
      controller: _controller,
      onDetect: (capture) {
        for (final b in capture.barcodes) {
          final v = b.rawValue;
          if (v != null && v.isNotEmpty) {
            widget.onCode(v);
            return;
          }
        }
      },
      errorBuilder: (context, error) => Center(
        child: Padding(
          padding: const EdgeInsets.all(Space.xl),
          child: Text(
            error.errorCode == MobileScannerErrorCode.permissionDenied
                ? l.cameraDenied
                : l.errorServer,
            textAlign: TextAlign.center,
            style: context.text.bodyLarge?.copyWith(color: Colors.white),
          ),
        ),
      ),
    );
  }
}

/// Scan a barcode (or type it) to see its prices nearby, its history and whether a deal is real.
class ScanScreen extends StatefulWidget {
  const ScanScreen({super.key});

  @override
  State<ScanScreen> createState() => _ScanScreenState();
}

class _ScanScreenState extends State<ScanScreen> {
  final _code = TextEditingController();
  bool _open = false; // a product page is open: ignore the camera until it closes
  bool _receipt = false; // receipt mode: no live camera, take a photo instead

  @override
  void dispose() {
    _code.dispose();
    super.dispose();
  }

  Future<void> _show(String code) async {
    final c = code.replaceAll(RegExp(r'\D'), '');
    if (c.isEmpty || _open) return;
    _open = true;
    FocusScope.of(context).unfocus();
    await Navigator.of(context).push(MaterialPageRoute(builder: (_) => ProductScreen(barcode: c)));
    _open = false;
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    return Scaffold(
      appBar: AppBar(title: Text(_receipt ? l.scanReceipt : l.scanTitle)),
      body: ListView(
        padding: const EdgeInsets.all(Space.lg),
        children: [
          SegmentedButton<bool>(
            key: const Key('scan-mode'),
            segments: [
              ButtonSegment(
                value: false,
                icon: const Icon(Icons.qr_code_scanner),
                label: Text(l.scanModeProduct),
              ),
              ButtonSegment(
                value: true,
                icon: const Icon(Icons.receipt_long),
                label: Text(l.scanModeReceipt),
              ),
            ],
            selected: {_receipt},
            onSelectionChanged: (v) => setState(() => _receipt = v.first),
          ),
          const SizedBox(height: Space.lg),
          if (_receipt) const ReceiptPanel() else ..._product(context),
        ],
      ),
    );
  }

  List<Widget> _product(BuildContext context) {
    final l = L10n.of(context);
    final scanner = context.read<ScannerBuilder>();
    return [
      ClipRRect(
        borderRadius: BorderRadius.circular(Corner.lg),
        child: ColoredBox(
          color: Colors.black,
          child: AspectRatio(
            aspectRatio: 4 / 3,
            child: Stack(
              fit: StackFit.expand,
              children: [
                scanner(context, _show),
                IgnorePointer(
                  child: Center(
                    child: FractionallySizedBox(
                      widthFactor: 0.7,
                      heightFactor: 0.4,
                      child: DecoratedBox(
                        decoration: BoxDecoration(
                          border: Border.all(color: Colors.white, width: 3),
                          borderRadius: BorderRadius.circular(Corner.md),
                        ),
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
      const SizedBox(height: Space.sm),
      Text(l.scanHint, textAlign: TextAlign.center, style: context.text.bodyMedium),
      const SizedBox(height: Space.xl),
      SectionHeader(l.typeBarcode),
      Row(
        children: [
          Expanded(
            child: TextField(
              key: const Key('barcode-field'),
              controller: _code,
              keyboardType: TextInputType.number,
              textInputAction: TextInputAction.search,
              onSubmitted: _show,
              decoration: InputDecoration(
                hintText: l.barcodeHint,
                prefixIcon: const Icon(Icons.qr_code),
              ),
            ),
          ),
          const SizedBox(width: Space.md),
          PrimaryButton(
            key: const Key('check-button'),
            label: l.check,
            expand: false,
            onPressed: () => _show(_code.text),
          ),
        ],
      ),
    ];
  }
}
