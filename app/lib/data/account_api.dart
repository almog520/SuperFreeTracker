import 'dart:convert';

import 'package:http/http.dart' as http;

import 'api.dart';

/// Who is signed in, as the service knows them.
class AccountUser {
  const AccountUser({required this.id, this.name, this.email, this.image});

  factory AccountUser.fromJson(Map<String, dynamic> j) => AccountUser(
    id: '${j['user_id'] ?? j['id']}',
    name: j['name'] as String?,
    email: j['email'] as String?,
    image: j['image'] as String?,
  );

  final String id;
  final String? name;
  final String? email;
  final String? image;

  /// What to show: the name, else the email, else nothing.
  String? get label => (name?.trim().isNotEmpty ?? false) ? name : email;

  Map<String, dynamic> toJson() => {'id': id, 'name': name, 'email': email, 'image': image};
}

/// The signed-in calls: who am I, and my saved settings and list.
abstract interface class AccountApi {
  Future<AccountUser> me();

  /// The saved settings, or null if this account never saved any.
  Future<Map<String, dynamic>?> loadSettings();
  Future<void> saveSettings(Map<String, dynamic> settings);
}

class HttpAccountApi implements AccountApi {
  HttpAccountApi(this.baseUrl, this.token, {http.Client? client})
    : _client = client ?? http.Client();

  final String baseUrl;

  /// A fresh access token for each call.
  final Future<String> Function() token;
  final http.Client _client;
  static const _timeout = Duration(seconds: 40);

  Future<Map<String, String>> _headers() async => {
    'authorization': 'Bearer ${await token()}',
    'content-type': 'application/json',
  };

  @override
  Future<AccountUser> me() async {
    final h = await _headers();
    final j = await sendRequest(() => _client.get(Uri.parse('$baseUrl/me'), headers: h), _timeout);
    return AccountUser.fromJson(j as Map<String, dynamic>);
  }

  @override
  Future<Map<String, dynamic>?> loadSettings() async {
    final h = await _headers();
    final j = await sendRequest(
      () => _client.get(Uri.parse('$baseUrl/me/settings'), headers: h),
      _timeout,
    );
    return (j as Map<String, dynamic>)['settings'] as Map<String, dynamic>?;
  }

  @override
  Future<void> saveSettings(Map<String, dynamic> settings) async {
    final h = await _headers();
    await sendRequest(
      () => _client.put(Uri.parse('$baseUrl/me/settings'), headers: h, body: jsonEncode(settings)),
      _timeout,
    );
  }
}
