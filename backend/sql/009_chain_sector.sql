-- Chains now include a drugstore (Super-Pharm). The app can leave pharmacies out.

alter table chain add column if not exists sector text not null default 'supermarket'
    check (sector in ('supermarket', 'pharmacy'));
