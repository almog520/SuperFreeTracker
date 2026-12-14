-- Some chains file "spend ₪59.90, get a gift" as a quantity deal: min qty 5990, price ~0.
-- Read literally that is a 100%-off deal. Deals needing more than 50 units, or costing
-- nothing, are not real per-item prices: leave them out of prices, totals and deals.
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
  and pi.min_qty <= 50
  and coalesce(pi.unit_price_agorot, 1) > 0
  and (p.starts_at is null or p.starts_at <= now() at time zone 'Asia/Jerusalem')
  and (p.ends_at is null or p.ends_at >= now() at time zone 'Asia/Jerusalem');
