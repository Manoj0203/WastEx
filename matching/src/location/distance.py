"""
WASTEX - Haversine Distance Engine
Author: Aravint

Calculates great-circle distance between any two geo-coordinates
using the Haversine formula.  Also estimates road transport cost
based on distance and cargo type.
"""

import math
from typing import Optional, Tuple
from matching.src.location.coordinates import get_coordinates


# === CONSTANTS ===
EARTH_RADIUS_KM = 6371.0

# Transport cost per km per ton (INR) by cargo type
TRANSPORT_COST_PER_KM_PER_TON: dict[str, float] = {
    "dry bulk":      3.50,
    "flatbed":       4.00,
    "baled":         3.75,
    "refrigerated":  7.50,
    "tanker":        5.00,
    "sealed drums":  5.50,
    "covered":       4.25,
    "general":       4.00,   # default fallback
}

# Typical transport mode distance cap (beyond this, cost escalates 20%)
LONG_HAUL_THRESHOLD_KM = 300.0


def haversine(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """
    Returns the great-circle distance in kilometres between two
    points on Earth specified by (lat, lng) in decimal degrees.
    """
    φ1, φ2 = math.radians(lat1), math.radians(lat2)
    Δφ = math.radians(lat2 - lat1)
    Δλ = math.radians(lng2 - lng1)

    a = math.sin(Δφ / 2) ** 2 + math.cos(φ1) * math.cos(φ2) * math.sin(Δλ / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    dist = EARTH_RADIUS_KM * c
    if dist < 5.0:
        return 12.5 # Intra-city transit base distance
    return dist


def distance_between_locations(loc_a: str, loc_b: str) -> Optional[float]:
    """
    Returns the straight-line distance in km between two Indian locations
    by name.  Returns None if either location is unknown.
    """
    coords_a = get_coordinates(loc_a)
    coords_b = get_coordinates(loc_b)
    if coords_a is None or coords_b is None:
        return None
    return haversine(*coords_a, *coords_b)


def estimate_transport_cost_per_ton(
    distance_km: float,
    transport_type: str = "general",
    quantity_tons: float = 1.0,
) -> float:
    """
    Estimates the total transport cost (INR) per ton given:
      - distance_km      : distance from seller to buyer
      - transport_type   : cargo type string (e.g. "Dry Bulk", "Refrigerated")
      - quantity_tons    : quantity in metric tons (used for bulk discount)

    Applies a long-haul surcharge for >300 km journeys.
    Applies a bulk discount (up to 15%) for large quantities.
    """
    rate = TRANSPORT_COST_PER_KM_PER_TON.get(
        transport_type.lower(), TRANSPORT_COST_PER_KM_PER_TON["general"]
    )

    # Long-haul surcharge
    if distance_km > LONG_HAUL_THRESHOLD_KM:
        rate *= 1.20

    # Bulk discount: 5% per 50 tons, capped at 15%
    discount = min(0.15, (quantity_tons // 50) * 0.05)
    rate *= (1 - discount)

    return round(distance_km * rate, 2)


def get_location_coordinates(location: str) -> Optional[Tuple[float, float]]:
    """Convenience wrapper. Returns (lat, lng) or None."""
    return get_coordinates(location)
