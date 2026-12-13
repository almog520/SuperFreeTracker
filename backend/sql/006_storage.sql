-- Milestone 7: keep the database inside Neon's free 0.5 GB.

-- Product lookups across branches use the primary key (store_pk, product_id, ...) instead.
drop index if exists price_product_idx;

-- Branch links are inserted and deleted only when they change, so they no longer carry a date.
-- The day each branch's promotions were loaded is kept here instead, like price_load.
alter table promotion_store drop column if exists last_seen;

create table if not exists promo_load (
    store_pk     bigint not null references store (store_pk),
    promo_date   date not null,
    source_file  text,
    promo_count  integer not null,
    loaded_at    timestamptz not null default now(),
    primary key (store_pk, promo_date)
);
