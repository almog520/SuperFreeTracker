import 'package:material_ui/material_ui.dart';

import '../data/api.dart';
import '../design/components.dart';
import '../l10n/app_localizations.dart';

/// Loads with [load] and shows loading, error (with retry) or [builder]. Loads again when
/// [deps] changes (e.g. the radius or the clubs).
class AsyncView<T> extends StatefulWidget {
  const AsyncView({
    super.key,
    required this.load,
    required this.builder,
    this.deps,
    this.notFound,
  });

  final Future<T> Function() load;
  final Widget Function(BuildContext context, T data, VoidCallback reload) builder;
  final Object? deps;

  /// Shown instead of the error view when the service says "not found".
  final Widget Function(BuildContext context)? notFound;

  @override
  State<AsyncView<T>> createState() => _AsyncViewState<T>();
}

class _AsyncViewState<T> extends State<AsyncView<T>> {
  late Future<T> _future;

  @override
  void initState() {
    super.initState();
    _future = widget.load();
  }

  @override
  void didUpdateWidget(covariant AsyncView<T> old) {
    super.didUpdateWidget(old);
    if (old.deps != widget.deps) _future = widget.load();
  }

  void _reload() {
    final next = widget.load();
    setState(() {
      _future = next;
    });
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<T>(
      future: _future,
      builder: (context, snap) {
        if (snap.connectionState != ConnectionState.done) return const LoadingView();
        if (snap.hasError) {
          final e = snap.error;
          if (e is ApiException && e.kind == ApiErrorKind.notFound && widget.notFound != null) {
            return widget.notFound!(context);
          }
          return ErrorView(message: errorMessage(context, e), onRetry: _reload);
        }
        return widget.builder(context, snap.data as T, _reload);
      },
    );
  }
}

String errorMessage(BuildContext context, Object? e) {
  final l = L10n.of(context);
  if (e is ApiException && e.kind == ApiErrorKind.offline) return l.errorOffline;
  return l.errorServer;
}
