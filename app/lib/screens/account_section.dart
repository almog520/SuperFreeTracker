import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../design/components.dart';
import '../l10n/app_localizations.dart';
import '../state/account.dart';

/// Settings' account card: sign in with Google, or who is signed in and sign out.
class AccountSection extends StatelessWidget {
  const AccountSection({super.key});

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final a = context.watch<Account>();
    return AppCard(
      key: const Key('account'),
      child: switch (a.status) {
        AccountStatus.unavailable => _Line(icon: Icons.cloud_off_outlined, text: l.signInDemo),
        AccountStatus.signedIn => _SignedIn(account: a),
        AccountStatus.signedOut || AccountStatus.working => _SignedOut(account: a),
      },
    );
  }
}

class _SignedOut extends StatelessWidget {
  const _SignedOut({required this.account});
  final Account account;

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final working = account.status == AccountStatus.working;
    final problem = switch (account.problem) {
      AccountProblem.none => null,
      AccountProblem.failed => l.signInFailed,
      AccountProblem.offline => l.errorOffline,
      AccountProblem.expired => l.signInExpired,
    };
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        _Line(icon: Icons.sync, text: l.signInWhy),
        if (problem != null) ...[
          const SizedBox(height: Space.md),
          Text(
            problem,
            key: const Key('account-problem'),
            style: context.text.bodyMedium?.copyWith(color: context.colors.error),
          ),
          if (account.detail != null)
            Text(
              l.signInDetail(account.detail!),
              style: context.text.bodySmall?.copyWith(color: context.colors.onSurfaceVariant),
            ),
        ],
        const SizedBox(height: Space.md),
        PrimaryButton(
          key: const Key('sign-in'),
          label: working ? l.signingIn : l.signInGoogle,
          icon: Icons.login,
          onPressed: working ? null : account.signIn,
        ),
      ],
    );
  }
}

class _SignedIn extends StatelessWidget {
  const _SignedIn({required this.account});
  final Account account;

  Future<void> _signOut(BuildContext context) async {
    final messenger = ScaffoldMessenger.of(context);
    final text = L10n.of(context).signedOutKept;
    await account.signOut();
    messenger.showSnackBar(SnackBar(content: Text(text)));
  }

  @override
  Widget build(BuildContext context) {
    final l = L10n.of(context);
    final u = account.user;
    final label = u?.label;
    final initial = (label == null || label.isEmpty) ? null : label.characters.first.toUpperCase();
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          children: [
            CircleAvatar(
              backgroundColor: context.colors.primaryContainer,
              foregroundColor: context.colors.onPrimaryContainer,
              child: initial == null ? const Icon(Icons.person) : Text(initial),
            ),
            const SizedBox(width: Space.md),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  if (label != null)
                    Text(label, style: context.text.titleMedium, key: const Key('account-name')),
                  if (u?.email != null && u!.email != label)
                    Text(
                      u.email!,
                      style: context.text.bodyMedium?.copyWith(
                        color: context.colors.onSurfaceVariant,
                      ),
                    ),
                ],
              ),
            ),
          ],
        ),
        const SizedBox(height: Space.md),
        _Line(icon: Icons.cloud_done_outlined, text: l.signedInSynced),
        const SizedBox(height: Space.md),
        SecondaryButton(
          key: const Key('sign-out'),
          label: l.signOut,
          icon: Icons.logout,
          onPressed: () => _signOut(context),
        ),
      ],
    );
  }
}

class _Line extends StatelessWidget {
  const _Line({required this.icon, required this.text});
  final IconData icon;
  final String text;

  @override
  Widget build(BuildContext context) => Row(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Icon(icon, color: context.colors.primary),
      const SizedBox(width: Space.md),
      Expanded(child: Text(text, style: context.text.bodyLarge)),
    ],
  );
}
