-- Milestone 4: chains, stores and area settings.

create table if not exists chain (
    chain_key     text primary key,           -- e.g. 'shufersal'
    name_en       text not null,
    name_he       text not null,
    gs1_chain_id  text,                        -- 13-digit prefix in file names
    source        text not null check (source in ('direct', 'kaggle'))
);

create table if not exists store (
    store_pk        bigserial primary key,
    chain_key       text not null references chain (chain_key),
    branch_code     text not null,             -- StoreId as published, leading zeros removed
    sub_chain_id    text,
    sub_chain_name  text,
    name            text,
    address         text,
    city_code       text,                      -- CBS locality code, e.g. 6600 = Holon
    city_name       text,
    zip_code        text,
    lat             double precision,
    lon             double precision,
    geo_precision   text check (geo_precision in ('address', 'city')),
    distance_km     numeric(6, 2),             -- from the area centre, at load time
    in_area         boolean not null default false,
    is_active       boolean not null default true,
    first_seen      date not null default current_date,
    last_seen       date not null default current_date,
    unique (chain_key, branch_code)
);

create index if not exists store_in_area_idx on store (in_area) where is_active;

-- Area settings. The ingestion keeps branches inside this circle; users choose a
-- smaller radius in the app.
create table if not exists app_setting (
    key    text primary key,
    value  text not null
);

insert into app_setting (key, value) values
    ('area_center_lat', '32.0108'),
    ('area_center_lon', '34.7800'),
    ('area_center_name', 'Holon'),
    ('area_radius_km', '10')
on conflict (key) do nothing;
