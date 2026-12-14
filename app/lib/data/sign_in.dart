import 'package:flutter/services.dart';
import 'package:flutter_appauth/flutter_appauth.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

/// Sign-in failed for a reason worth showing (not the user closing the page).
class SignInFailure implements Exception {
  const SignInFailure(this.detail);
  final String detail;

  @override
  String toString() => 'SignInFailure($detail)';
}

/// The session ended on the server (expired or revoked): sign in again.
class SignedOutException implements Exception {
  const SignedOutException();
}

/// Signs in and hands out access tokens. An interface so tests and the demo need no browser.
abstract interface class AuthService {
  /// True when a session saved on this phone is still there.
  Future<bool> restore();

  /// Opens the sign-in page. True when signed in, false when the user closed it.
  /// Throws [SignInFailure] when it went wrong.
  Future<bool> signIn();

  Future<void> signOut();

  /// A valid access token, refreshed when needed. Throws [SignedOutException] when
  /// the session is gone.
  Future<String> accessToken();
}

/// Where sign-in lives. The client id is public (a phone app can't keep a secret; PKCE
/// protects the exchange instead).
class AuthConfig {
  const AuthConfig({
    this.issuer =
        'https://ep-red-cake-bg9e3o5e.neonauth.c-9.eu-central-1.aws.neon.tech/neondb/auth',
    this.clientId = 'kOtiELhBsrBlGeXdmiNuioSxlvErkFkZ',
    this.api = 'https://superfreetracker-api.onrender.com',
  });

  final String issuer;
  final String clientId;

  /// The API's address: tokens are issued for it (the "resource").
  final String api;

  String get redirectUrl => '$api/auth/callback';
  List<String> get scopes => const ['openid', 'profile', 'email', 'offline_access'];
  Map<String, String> get extra => {'resource': api};
  AuthorizationServiceConfiguration get endpoints => AuthorizationServiceConfiguration(
    authorizationEndpoint: '$issuer/oauth2/authorize',
    tokenEndpoint: '$issuer/oauth2/token',
  );
}

/// OAuth 2 with PKCE through the phone's browser (Neon Auth signs in with Google).
/// The refresh token is kept in the phone's encrypted storage; access tokens only in memory.
class OAuthService implements AuthService {
  OAuthService({
    this.config = const AuthConfig(),
    FlutterAppAuth? appAuth,
    FlutterSecureStorage? storage,
  }) : _appAuth = appAuth ?? const FlutterAppAuth(),
       _storage = storage ?? const FlutterSecureStorage();

  final AuthConfig config;
  final FlutterAppAuth _appAuth;
  final FlutterSecureStorage _storage;
  static const _refreshKey = 'refresh_token';

  String? _access;
  DateTime? _expires;
  Future<String>? _refreshing;

  @override
  Future<bool> restore() async {
    try {
      return await _storage.read(key: _refreshKey) != null;
    } on PlatformException {
      return false;
    }
  }

  @override
  Future<bool> signIn() async {
    final AuthorizationResponse auth;
    try {
      auth = await _appAuth.authorize(
        AuthorizationRequest(
          config.clientId,
          config.redirectUrl,
          serviceConfiguration: config.endpoints,
          scopes: config.scopes,
          additionalParameters: config.extra,
        ),
      );
    } on FlutterAppAuthUserCancelledException {
      return false;
    } on PlatformException catch (e) {
      throw SignInFailure(_describe(e));
    }
    // Exchange the code ourselves: the "resource" must be sent here too, or the service
    // returns a token the API can't read.
    try {
      final t = await _appAuth.token(
        TokenRequest(
          config.clientId,
          config.redirectUrl,
          serviceConfiguration: config.endpoints,
          grantType: GrantType.authorizationCode,
          authorizationCode: auth.authorizationCode,
          codeVerifier: auth.codeVerifier,
          nonce: auth.nonce,
          scopes: config.scopes,
          additionalParameters: config.extra,
        ),
      );
      await _keep(t);
      return true;
    } on PlatformException catch (e) {
      throw SignInFailure(_describe(e));
    }
  }

  @override
  Future<void> signOut() async {
    _access = null;
    _expires = null;
    await _storage.delete(key: _refreshKey);
  }

  @override
  Future<String> accessToken() {
    final soon = DateTime.now().add(const Duration(minutes: 2));
    if (_access != null && _expires != null && _expires!.isAfter(soon)) {
      return Future.value(_access);
    }
    // One refresh at a time: refresh tokens are single-use.
    return _refreshing ??= _refresh().whenComplete(() => _refreshing = null);
  }

  Future<String> _refresh() async {
    final refresh = await _storage.read(key: _refreshKey);
    if (refresh == null) throw const SignedOutException();
    try {
      final t = await _appAuth.token(
        TokenRequest(
          config.clientId,
          config.redirectUrl,
          serviceConfiguration: config.endpoints,
          refreshToken: refresh,
          grantType: GrantType.refreshToken,
          scopes: config.scopes,
          additionalParameters: config.extra,
        ),
      );
      await _keep(t);
      return _access!;
    } on FlutterAppAuthPlatformException catch (e) {
      if (e.platformErrorDetails.error == FlutterAppAuthOAuthError.invalidGrant) {
        await signOut();
        throw const SignedOutException();
      }
      rethrow;
    }
  }

  Future<void> _keep(TokenResponse t) async {
    if (t.accessToken == null) throw const SignInFailure('no access token');
    _access = t.accessToken;
    _expires = t.accessTokenExpirationDateTime ?? DateTime.now().add(const Duration(minutes: 50));
    if (t.refreshToken != null) await _storage.write(key: _refreshKey, value: t.refreshToken);
  }

  static String _describe(PlatformException e) {
    if (e is FlutterAppAuthPlatformException) {
      final d = e.platformErrorDetails;
      return [
        d.error,
        d.errorDescription,
        d.rootCauseDebugDescription,
      ].whereType<String>().join(' · ');
    }
    return e.message ?? e.code;
  }
}
