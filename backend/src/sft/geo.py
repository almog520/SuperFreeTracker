"""Area settings and distance helpers."""

from __future__ import annotations

import math

# Holon city centre (approximate). The app lets each user pick their own point later.
HOLON = (32.0108, 34.7800)
DEFAULT_RADIUS_KM = 20.0

_EARTH_RADIUS_KM = 6371.0088


def haversine_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    """Great-circle distance between two (lat, lon) points, in kilometres."""
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    h = (
        math.sin((lat2 - lat1) / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    )
    return 2 * _EARTH_RADIUS_KM * math.asin(math.sqrt(h))


def within_radius(
    point: tuple[float, float],
    centre: tuple[float, float] = HOLON,
    radius_km: float = DEFAULT_RADIUS_KM,
) -> bool:
    return haversine_km(point, centre) <= radius_km
