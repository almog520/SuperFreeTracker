-- Online, delivery and marketplace "branches" (web addresses, Wolt listings) are not places
-- you can walk into, so they never count as in the area.
alter table store add column if not exists is_online boolean not null default false;
