-- The API logs in as sft_api: read-only on price data, may write only saved settings.
-- The role itself (with its password) is created once by hand; this file keeps its rights
-- in the repository and is a no-op where the role doesn't exist (tests, new branches).
do $$
begin
  if exists (select 1 from pg_roles where rolname = 'sft_api') then
    grant usage on schema public to sft_api;
    grant select on all tables in schema public to sft_api;
    grant insert, update on user_settings to sft_api;
    -- Tables made by later migrations (run as the owner) are readable too.
    execute format(
      'alter default privileges for role %I in schema public grant select on tables to sft_api',
      current_user
    );
    -- Name and email for /me, where Neon Auth is set up. Skipped if it can't be granted.
    if to_regclass('neon_auth."user"') is not null then
      begin
        grant usage on schema neon_auth to sft_api;
        grant select (id, name, email, image) on neon_auth."user" to sft_api;
      exception when insufficient_privilege then
        raise notice 'neon_auth.user not granted to sft_api';
      end;
    end if;
  end if;
end
$$;
