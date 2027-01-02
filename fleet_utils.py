# fleet_utils.py
# Catch-all helpers since 2013. Much of this is unused (mean, format_percent, is_due,
# parse_service_date, chunk_list) -- kept until Fleet Ops agrees they can go.

MILES_PER_KM = 0.621371


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles (used for the UK partner report)."""
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a number with one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a percentage as a whole number."""
    return f"{int(value)}%"


def mean(values: list[float]) -> float:
    """Average of the values, or 0 for an empty list."""
    if not values:
        return 0
    return sum(values) / len(values)


def is_due(pct: float, threshold: float) -> bool:
    """True if the wear percentage has reached the threshold."""
    return pct >= threshold


def parse_service_date(text: str) -> tuple[int, int, int] | None:
    """Parse 'DD.MM.YYYY' from the old garage form into (year, month, day)."""
    parts = text.split(".")
    if len(parts) != 3:
        return None
    day, month, year = (int(p) for p in parts)
    return (year, month, day)


def chunk_list(items: list, size: int) -> list[list]:
    """Split a list into chunks of at most `size` items."""
    return [items[i:i + size] for i in range(0, len(items), size)]
