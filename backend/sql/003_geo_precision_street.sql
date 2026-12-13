-- Allow street-level locations (street found, house number not).
alter table store drop constraint if exists store_geo_precision_check;
alter table store add constraint store_geo_precision_check
    check (geo_precision in ('address', 'street', 'city'));
