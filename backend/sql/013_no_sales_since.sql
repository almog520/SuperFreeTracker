-- Set when a branch's newest price list says it stopped selling: the date of its last sale.
-- Such a branch is hidden in the app; it is still loaded, and the date is cleared when a list
-- shows a recent sale again. Null for chains that don't publish sale dates.
alter table store add column if not exists no_sales_since date;
