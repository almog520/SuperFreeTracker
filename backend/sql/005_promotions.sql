-- Milestone 6: clubs, promotions and the effective price of an item at a branch.

-- A chain's club or credit card, as named in the promotion files.
create table if not exists club (
    club_id      serial primary key,
    chain_key    text not null references chain (chain_key),
    club_type    smallint not null check (club_type in (1, 2)),  -- 1 = chain club, 2 = credit card
    label        text not null,              -- as published, spaces collapsed
    name_he      text not null,
    name_en      text not null,
    is_public    boolean not null default true,  -- false for e.g. an employees' club
    join_info_he text,
    join_info_en text,
    unique (chain_key, label)
);

-- A promotion, once per chain (the same promotion id runs at many branches).
create table if not exists promotion (
    promo_pk            bigserial primary key,
    chain_key           text not null references chain (chain_key),
    promotion_id        text not null,
    description         text,
    starts_at           timestamp,
    ends_at             timestamp,
    club_any            integer[] not null default '{}',  -- empty = everyone; else any of these
    other_condition     boolean not null default false,   -- vouchers, payment method, etc.
    min_basket_agorot   integer,             -- "מעל 75": only with a basket of at least this
    max_qty             numeric(10, 3),      -- "מוגבל ל3" / "מו3"
    is_priced           boolean not null,    -- false: shown as text only (coupons, gifts, ...)
    reason_unpriced     text,
    last_seen           date not null,
    unique (chain_key, promotion_id)
);

-- The deal for one product inside a promotion. Exactly one of unit_price_agorot and
-- discount_pct is set for priced promotions.
create table if not exists promotion_item (
    promo_pk           bigint not null references promotion (promo_pk) on delete cascade,
    product_id         integer not null references product (product_id),
    min_qty            numeric(10, 3) not null default 1,
    unit_price_agorot  integer,              -- price of one unit (or kg) under the deal
    discount_pct       numeric(5, 2),        -- percent off the regular price
    primary key (promo_pk, product_id)
);

create index if not exists promotion_item_product_idx on promotion_item (product_id);

-- Which branches run a promotion, as of their latest PromoFull.
create table if not exists promotion_store (
    promo_pk   bigint not null references promotion (promo_pk) on delete cascade,
    store_pk   bigint not null references store (store_pk),
    last_seen  date not null,
    primary key (store_pk, promo_pk)
);

-- Deal price per branch, product and promotion, for promotions running today.
create or replace view promo_offer as
select ps.store_pk, pi.product_id, p.promo_pk, p.club_any, p.other_condition,
       p.min_basket_agorot, pi.min_qty, cp.price_agorot as regular_agorot,
       coalesce(pi.unit_price_agorot,
                round(cp.price_agorot * (100 - pi.discount_pct) / 100.0)::integer)
           as deal_agorot
from promotion p
join promotion_store ps on ps.promo_pk = p.promo_pk
join promotion_item pi on pi.promo_pk = p.promo_pk
join price_history cp on cp.store_pk = ps.store_pk and cp.product_id = pi.product_id
                     and cp.valid_to is null
where p.is_priced
  and (p.starts_at is null or p.starts_at <= now() at time zone 'Asia/Jerusalem')
  and (p.ends_at is null or p.ends_at >= now() at time zone 'Asia/Jerusalem');

-- Effective price of every product at a branch for a shopper with the given clubs and basket.
-- A deal counts when it is cheaper than the regular price, needs no other condition, all its
-- club needs are met (empty club_any = everyone), and the basket reaches its minimum.
create or replace function effective_prices(
    p_store bigint, p_clubs integer[] default '{}', p_basket_agorot integer default 0)
returns table (product_id integer, regular_agorot integer, effective_agorot integer,
               promo_pk bigint, min_qty numeric)
language sql stable as $$
    select cp.product_id, cp.price_agorot,
           coalesce(best.deal_agorot, cp.price_agorot), best.promo_pk, best.min_qty
    from price_history cp
    left join lateral (
        select o.deal_agorot, o.promo_pk, o.min_qty
        from promo_offer o
        where o.store_pk = cp.store_pk and o.product_id = cp.product_id
          and not o.other_condition
          and (cardinality(o.club_any) = 0 or o.club_any && p_clubs)
          and coalesce(o.min_basket_agorot, 0) <= p_basket_agorot
          and o.deal_agorot < cp.price_agorot
        order by o.deal_agorot, o.promo_pk
        limit 1
    ) best on true
    where cp.store_pk = p_store and cp.valid_to is null
$$;
