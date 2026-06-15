# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Utility Helpers
# ============================================

import uuid
from datetime import datetime, timezone
from typing import Any


def utc_now() -> datetime:
    """Get current UTC timestamp."""
    return datetime.now(timezone.utc)


def generate_uuid() -> str:
    """Generate a new UUID4 string."""
    return str(uuid.uuid4())


def clamp_score(value: float, min_val: float = 0.0, max_val: float = 100.0) -> float:
    """Clamp a score value to the valid range [0, 100]."""
    return max(min_val, min(max_val, value))


def format_usd(value: float) -> str:
    """Format a number as USD string."""
    if abs(value) >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"
    elif abs(value) >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    elif abs(value) >= 1_000:
        return f"${value / 1_000:.2f}K"
    else:
        return f"${value:.2f}"


def format_percent(value: float) -> str:
    """Format a decimal as percentage string."""
    return f"{value:+.2f}%"


def get_tier(score: float) -> str:
    """Get opportunity tier from score value."""
    if score >= 90:
        return "exceptional"
    elif score >= 75:
        return "strong"
    elif score >= 60:
        return "moderate"
    elif score >= 40:
        return "weak"
    else:
        return "avoid"


def truncate(text: str, max_length: int = 200) -> str:
    """Truncate text with ellipsis if too long."""
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safe division that returns default on zero denominator."""
    if denominator == 0:
        return default
    return numerator / denominator


def dict_to_flat(d: dict[str, Any], prefix: str = "") -> dict[str, Any]:
    """Flatten a nested dictionary for logging."""
    items: list[tuple[str, Any]] = []
    for key, value in d.items():
        new_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            items.extend(dict_to_flat(value, new_key).items())
        else:
            items.append((new_key, value))
    return dict(items)
