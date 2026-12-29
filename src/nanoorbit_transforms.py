"""Fonctions utilitaires de transformation et validation pour NanoOrbit."""

from __future__ import annotations

import re


def kelvin_to_celsius(temp_kelvin: float | None) -> float | None:
    """Convertit une température en Kelvin vers Celsius (arrondie à 2 décimales)."""
    if temp_kelvin is None or temp_kelvin < 0:
        return None
    return round(temp_kelvin - 273.15, 2)


def normalize_satellite_id(raw_id: str | None) -> str | None:
    """Normalise un identifiant satellite (ex. 'no_1' -> 'NO-01')."""
    if not raw_id:
        return None
    cleaned = raw_id.strip().upper().replace("_", "-")
    match = re.fullmatch(r"NO-?(\d+)", cleaned)
    if match:
        return f"NO-{int(match.group(1)):02d}"
    return cleaned


def is_valid_temp_celsius(temp_c: float | None, min_c: float = -120.0, max_c: float = 150.0) -> bool:
    """Vérifie qu'une température en degrés Celsius reste dans une plage plausible."""
    if temp_c is None:
        return False
    return min_c <= temp_c <= max_c
