"""
India Post DIGIPIN encoder and decoder.

Based on the Department of Posts DIGIPIN Technical Specification:
- Bounding box: latitude 2.5 to 38.5, longitude 63.5 to 99.5
- 4 x 4 recursive grid
- Official grid labels, rows north-to-south and columns west-to-east

System storage format is 10 continuous characters. The app displays the
optional 3-4-3 grouping recommended in the May 2026 technical revision.
"""

GRID = (
    ("F", "C", "9", "8"),
    ("J", "3", "2", "7"),
    ("K", "4", "5", "6"),
    ("L", "M", "P", "T"),
)
ALPHABET = "23456789CJKLMPFT"

MIN_LAT = 2.5
MAX_LAT = 38.5
MIN_LON = 63.5
MAX_LON = 99.5
CODE_LENGTH = 10


def _validate_coordinates(latitude: float, longitude: float) -> None:
    if not (MIN_LAT <= latitude <= MAX_LAT):
        raise ValueError(
            f"Latitude must be between {MIN_LAT}° and {MAX_LAT}° for DIGIPIN."
        )
    if not (MIN_LON <= longitude <= MAX_LON):
        raise ValueError(
            f"Longitude must be between {MIN_LON}° and {MAX_LON}° for DIGIPIN."
        )


def encode(latitude: float, longitude: float) -> str:
    """Return the 10-character continuous DIGIPIN for a coordinate."""
    latitude = float(latitude)
    longitude = float(longitude)
    _validate_coordinates(latitude, longitude)

    south, north = MIN_LAT, MAX_LAT
    west, east = MIN_LON, MAX_LON
    result = []

    for _ in range(CODE_LENGTH):
        lat_step = (north - south) / 4.0
        lon_step = (east - west) / 4.0

        # Rows are counted from north to south; columns west to east.
        row = int((north - latitude) / lat_step)
        col = int((longitude - west) / lon_step)

        # The north/east outer edges belong to the final available cell.
        row = max(0, min(3, row))
        col = max(0, min(3, col))

        result.append(GRID[row][col])

        new_north = north - row * lat_step
        new_south = new_north - lat_step
        new_west = west + col * lon_step
        new_east = new_west + lon_step

        south, north = new_south, new_north
        west, east = new_west, new_east

    return "".join(result)


def format_display(code: str) -> str:
    """Format a raw code in the current 3-4-3 display grouping."""
    raw = normalize(code)
    return f"{raw[:3]} {raw[3:7]} {raw[7:]}"


def normalize(code: str) -> str:
    """Remove presentation separators and validate a 10-character code."""
    raw = "".join(ch for ch in str(code).upper() if ch not in " -")
    if len(raw) != CODE_LENGTH or any(ch not in ALPHABET for ch in raw):
        raise ValueError("DIGIPIN must contain exactly 10 valid DIGIPIN characters.")
    return raw


def decode(code: str) -> tuple[float, float]:
    """Return the centre latitude/longitude of a DIGIPIN cell."""
    raw = normalize(code)
    south, north = MIN_LAT, MAX_LAT
    west, east = MIN_LON, MAX_LON

    for char in raw:
        try:
            row = next(i for i, line in enumerate(GRID) if char in line)
            col = GRID[row].index(char)
        except StopIteration:
            raise ValueError(f"Invalid DIGIPIN character: {char}")

        lat_step = (north - south) / 4.0
        lon_step = (east - west) / 4.0

        new_north = north - row * lat_step
        new_south = new_north - lat_step
        new_west = west + col * lon_step
        new_east = new_west + lon_step
        south, north, west, east = new_south, new_north, new_west, new_east

    return ((south + north) / 2.0, (west + east) / 2.0)
