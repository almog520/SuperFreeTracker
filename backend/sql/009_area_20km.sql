-- Grow the area from 10 km to 20 km around Holon (2026-12-14). Only changes the setting if it
-- still holds the original default, so a radius chosen by hand is kept. The next Stores run
-- geocodes and flags the newly covered branches; Prices and Promotions then load them.
update app_setting set value = '20' where key = 'area_radius_km' and value = '10';
