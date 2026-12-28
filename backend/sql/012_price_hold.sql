-- A branch's newest price list that was much shorter than the one before it, so it was not merged:
-- the branch keeps its previous prices for a few days (MAX_HOLD_DAYS in sft/prices.py).
-- One row per branch, removed when a list is accepted. price_load only has accepted lists.
create table if not exists price_hold (
    store_pk     bigint primary key references store (store_pk),
    price_date   date not null,
    source_file  text,
    item_count   integer not null,
    held_at      timestamptz not null default now()
);
