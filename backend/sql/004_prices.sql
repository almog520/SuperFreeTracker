-- Milestone 5: products and price history (slowly changing dimension, type 2).

-- One row per product. Barcoded items are shared across chains (key = GTIN-14). Items with a
-- chain's internal code (mostly weighed goods) are per chain (key = '<chain>:<code>').
create table if not exists product (
    product_id       serial primary key,
    item_key         text not null unique,
    gtin             text,                   -- canonical GTIN-14, null for internal codes
    chain_key        text references chain (chain_key),  -- set only for internal codes
    name_he          text not null,
    name_en          text,                   -- filled later
    manufacturer     text,
    quantity         numeric(12, 3),
    unit_qty         text,                   -- unit label as published, e.g. 'גרם'
    unit_of_measure  text,                   -- unit of unit_price, e.g. '100 גרם'
    is_weighted      boolean not null default false,
    first_seen       date not null default current_date
);

create index if not exists product_gtin_idx on product (gtin) where gtin is not null;

-- Price history. A row holds one price for one product at one store over [valid_from, valid_to).
-- valid_to is exclusive; null means it is the current price. A new row is written only when
-- the price changes, so a price that holds for 200 days is one row, not 200.
-- Money is stored in agorot (integer): 7.90 ILS = 790.
create table if not exists price_history (
    store_pk           bigint not null references store (store_pk),
    product_id         integer not null references product (product_id),
    price_agorot       integer not null check (price_agorot >= 0),
    unit_price_agorot  integer,              -- price per unit_of_measure, as published
    valid_from         date not null,
    valid_to           date,
    primary key (store_pk, product_id, valid_from),
    check (valid_to is null or valid_to >= valid_from)
);

-- Exactly one current row per store and product.
create unique index if not exists price_current_uq
    on price_history (store_pk, product_id) where valid_to is null;
create index if not exists price_product_idx on price_history (product_id, valid_from);

-- What was loaded, per store and day. Guards against loading an older day over a newer one.
create table if not exists price_load (
    store_pk     bigint not null references store (store_pk),
    price_date   date not null,
    source_file  text,
    item_count   integer not null,
    changed      integer not null,
    loaded_at    timestamptz not null default now(),
    primary key (store_pk, price_date)
);

-- The current price per store and product, in shekels.
create or replace view current_price as
select h.store_pk, h.product_id, h.price_agorot / 100.0 as price,
       h.unit_price_agorot / 100.0 as unit_price, h.valid_from
from price_history h
where h.valid_to is null;
