import pytest

from sft.geo import HOLON, haversine_km, within_radius


def test_zero_distance():
    assert haversine_km(HOLON, HOLON) == 0


def test_holon_to_tel_aviv_azrieli_is_about_7_km():
    azrieli = (32.0745, 34.7920)
    assert haversine_km(HOLON, azrieli) == pytest.approx(7.2, abs=0.5)


def test_jerusalem_is_outside_10_km():
    assert not within_radius((31.7683, 35.2137))
    assert within_radius((32.0200, 34.7700))
