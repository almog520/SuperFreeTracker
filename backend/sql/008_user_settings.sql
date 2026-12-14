-- Settings a signed-in user keeps across phones (milestone 10). user_id is the Neon Auth user
-- id (the token's "sub"); the users themselves live in Neon Auth's own neon_auth schema.
create table if not exists user_settings (
    user_id    text primary key,
    settings   jsonb not null,
    updated_at timestamptz not null default now()
);
