-- Scanned receipts (receipts phase 1). Per signed-in user, keyed by the Neon Auth user id,
-- like user_settings. The photo is never stored, only the lines the user checked.
create table if not exists receipt (
    receipt_id    bigserial primary key,
    user_id       text not null,
    store_pk      bigint references store (store_pk),
    chain_key     text,
    purchased_on  date not null,
    purchased_at  text,               -- "19:47" as printed, if read
    total_agorot  integer,            -- the printed total, if read
    created_at    timestamptz not null default now()
);
create index if not exists receipt_user_day on receipt (user_id, purchased_on desc, receipt_id desc);

create table if not exists receipt_line (
    receipt_id          bigint not null references receipt (receipt_id) on delete cascade,
    line_no             integer not null,
    kind                text not null check (kind in ('item', 'discount')),
    product_id          integer references product (product_id),
    code                text,         -- barcode or chain code as read, kept to re-match later
    name                text,         -- the user's own label for a line with no product
    qty                 numeric,
    weight_kg           numeric,
    unit_price_agorot   integer,
    amount_agorot       integer not null,
    primary key (receipt_id, line_no)
);
create index if not exists receipt_line_product on receipt_line (product_id);

-- The API (role sft_api, see 009_api_role.sql) keeps receipts for its users.
do $$
begin
  if exists (select 1 from pg_roles where rolname = 'sft_api') then
    grant select, insert, update, delete on receipt, receipt_line to sft_api;
    grant usage on sequence receipt_receipt_id_seq to sft_api;
  end if;
end
$$;
