"""Google Open Location Code (Plus Code) helpers."""

from openlocationcode import openlocationcode as olc


def encode(latitude: float, longitude: float, code_length: int = 10) -> str:
    """Return a full Open Location Code (default: 10 significant digits)."""
    if not -90 <= float(latitude) <= 90:
        raise ValueError("Latitude must be between -90 and +90.")
    if not -180 <= float(longitude) <= 180:
        raise ValueError("Longitude must be between -180 and +180.")
    return olc.encode(float(latitude), float(longitude), codeLength=code_length)


def shorten(full_code: str, latitude: float, longitude: float) -> str:
    """Shorten a full Plus Code relative to the supplied reference point."""
    return olc.shorten(full_code, float(latitude), float(longitude))
