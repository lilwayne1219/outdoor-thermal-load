"""
Utility functions for thermal load calculations.
"""

from typing import Union

# Physical constants
R_AIR = 287.05  # Specific gas constant for air, J/(kg·K)
G = 9.80665     # Gravitational acceleration, m/s²
P0 = 101325     # Standard atmospheric pressure at sea level, Pa
T0 = 288.15     # Standard temperature at sea level, K (15°C)
RHO0 = 1.225    # Standard air density at sea level, kg/m³
LAPSE_RATE = 0.0065  # Temperature lapse rate, K/m


def celsius_to_kelvin(t_celsius: float) -> float:
    """Convert Celsius to Kelvin."""
    return t_celsius + 273.15


def kelvin_to_celsius(t_kelvin: float) -> float:
    """Convert Kelvin to Celsius."""
    return t_kelvin - 273.15


def mm_to_m(length_mm: float) -> float:
    """Convert millimeters to meters."""
    return length_mm / 1000.0


def calculate_surface_area(length_mm: float, width_mm: float, height_mm: float,
                           face: str) -> float:
    """
    Calculate surface area for a specific face of a rectangular enclosure.

    Args:
        length_mm, width_mm, height_mm: Enclosure dimensions in mm
        face: 'top', 'bottom', 'front', 'back', 'side_left', 'side_right'

    Returns:
        Surface area in m²
    """
    L = mm_to_m(length_mm)
    W = mm_to_m(width_mm)
    H = mm_to_m(height_mm)

    face = face.lower().strip()

    if face in ['top', 'bottom']:
        return L * W
    elif face in ['front', 'back']:
        return L * H
    elif face in ['side_left', 'side_right', 'side_north', 'side_south', 'side_east', 'side_west']:
        return W * H
    else:
        raise ValueError(f"Unknown face: {face}. Valid options: top, bottom, front, back, "
                         f"side_left, side_right, side_north, side_south, side_east, side_west")


def validate_range(value: float, min_val: float, max_val: float,
                   name: str) -> float:
    """Validate that a value is within acceptable range."""
    if not min_val <= value <= max_val:
        raise ValueError(f"{name} must be between {min_val} and {max_val}, got {value}")
    return value


def format_number(value: float, decimals: int = 3) -> str:
    """Format a number with specified decimal places."""
    return f"{value:.{decimals}f}"


def calculate_percentage_change(original: float, new: float) -> float:
    """Calculate percentage change from original to new value."""
    if original == 0:
        raise ValueError("Original value cannot be zero")
    return ((new - original) / original) * 100
