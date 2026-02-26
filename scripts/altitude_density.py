"""
Altitude air density calculation module.

Provides two atmospheric models:
1. Exponential model (simplified engineering approximation)
2. ISA International Standard Atmosphere model (more accurate)
"""

import argparse
import json
import math
from dataclasses import dataclass
from typing import Dict, Optional

from utils import RHO0, P0, T0, R_AIR, G, LAPSE_RATE, validate_range


@dataclass
class DensityResult:
    """Result of air density calculation."""
    altitude_m: float
    density: float           # Air density in kg/m³
    density_ratio: float     # Ratio to sea level density (ρ/ρ₀)
    pressure: Optional[float]  # Pressure in Pa
    temperature: Optional[float]  # Temperature in K


@dataclass
class ComparisonResult:
    """Comparison of two atmospheric models."""
    exponential: DensityResult
    isa: DensityResult
    difference_percent: float
    recommended: str


def exponential_model(altitude_m: float) -> DensityResult:
    """
    Calculate air density using exponential (power-law) model.

    Formula: ρ = ρ₀ × (1 - 2.256×10⁻⁵ × H)^5.256

    This is a simplified engineering approximation valid for
    troposphere (0-11km altitude).

    Args:
        altitude_m: Altitude in meters

    Returns:
        DensityResult with calculated density and ratio
    """
    validate_range(altitude_m, 0, 11000, "Altitude")

    # Scale height factor
    H = altitude_m
    factor = (1 - 2.256e-5 * H) ** 5.256

    density = RHO0 * factor
    density_ratio = density / RHO0

    return DensityResult(
        altitude_m=altitude_m,
        density=round(density, 6),
        density_ratio=round(density_ratio, 6),
        pressure=None,
        temperature=None
    )


def isa_model(altitude_m: float) -> DensityResult:
    """
    Calculate air density using International Standard Atmosphere (ISA) model.

    Troposphere (0-11km):
        T = T₀ - L × H
        P = P₀ × (T/T₀)^(g/(R×L))
        ρ = P / (R × T)

    Where:
        T₀ = 288.15 K (15°C)
        L = 0.0065 K/m (lapse rate)
        g = 9.80665 m/s²
        R = 287.05 J/(kg·K)

    Args:
        altitude_m: Altitude in meters

    Returns:
        DensityResult with calculated density, pressure, and temperature
    """
    validate_range(altitude_m, 0, 11000, "Altitude")

    H = altitude_m
    L = LAPSE_RATE

    # Temperature at altitude
    T = T0 - L * H

    # Pressure at altitude (using barometric formula)
    exponent = G / (R_AIR * L)
    P = P0 * (T / T0) ** exponent

    # Density from ideal gas law: ρ = P / (R × T)
    density = P / (R_AIR * T)
    density_ratio = density / RHO0

    return DensityResult(
        altitude_m=altitude_m,
        density=round(density, 6),
        density_ratio=round(density_ratio, 6),
        pressure=round(P, 2),
        temperature=round(T, 2)
    )


def compare_models(altitude_m: float) -> ComparisonResult:
    """
    Compare exponential and ISA models at a given altitude.

    Args:
        altitude_m: Altitude in meters

    Returns:
        ComparisonResult with both model results and recommendation
    """
    exp_result = exponential_model(altitude_m)
    isa_result = isa_model(altitude_m)

    # Calculate difference
    diff_percent = abs(exp_result.density - isa_result.density) / isa_result.density * 100

    # Recommend ISA for higher accuracy, exponential for quick estimates
    recommended = "isa" if altitude_m > 2000 else "either"

    return ComparisonResult(
        exponential=exp_result,
        isa=isa_result,
        difference_percent=round(diff_percent, 3),
        recommended=recommended
    )


def get_density_at_altitude(
    altitude_m: float,
    model: str = "isa"
) -> DensityResult:
    """
    Get air density at altitude using specified model.

    Args:
        altitude_m: Altitude in meters
        model: 'exponential', 'isa', or 'both'

    Returns:
        DensityResult for single model, or ComparisonResult for 'both'
    """
    model = model.lower()

    if model == "exponential":
        return exponential_model(altitude_m)
    elif model == "isa":
        return isa_model(altitude_m)
    elif model == "both":
        return compare_models(altitude_m)
    else:
        raise ValueError(f"Unknown model: {model}. Use 'exponential', 'isa', or 'both'")


def calculate_altitude_table(
    start_m: int = 0,
    end_m: int = 5000,
    step_m: int = 500
) -> Dict[int, Dict]:
    """
    Generate a table of air densities at various altitudes.

    Args:
        start_m: Starting altitude in meters
        end_m: Ending altitude in meters
        step_m: Step size in meters

    Returns:
        Dictionary mapping altitude to density values
    """
    table = {}
    for alt in range(start_m, end_m + step_m, step_m):
        comp = compare_models(alt)
        table[alt] = {
            'exponential': {
                'density_kg_m3': comp.exponential.density,
                'ratio': comp.exponential.density_ratio
            },
            'isa': {
                'density_kg_m3': comp.isa.density,
                'ratio': comp.isa.density_ratio,
                'pressure_Pa': comp.isa.pressure,
                'temperature_K': comp.isa.temperature
            },
            'difference_percent': comp.difference_percent
        }
    return table


def main():
    """CLI interface for altitude density calculation."""
    parser = argparse.ArgumentParser(
        description='Calculate air density at altitude'
    )
    parser.add_argument('--altitude', type=float, required=True,
                        help='Altitude in meters')
    parser.add_argument('--model', type=str, default='isa',
                        choices=['exponential', 'isa', 'both'],
                        help='Atmospheric model to use')
    parser.add_argument('--table', action='store_true',
                        help='Generate altitude table instead')

    args = parser.parse_args()

    if args.table:
        result = calculate_altitude_table()
        print(json.dumps(result, indent=2))
    elif args.model == 'both':
        result = compare_models(args.altitude)
        output = {
            'altitude_m': result.exponential.altitude_m,
            'exponential': {
                'density_kg_m3': result.exponential.density,
                'density_ratio': result.exponential.density_ratio
            },
            'isa': {
                'density_kg_m3': result.isa.density,
                'density_ratio': result.isa.density_ratio,
                'pressure_Pa': result.isa.pressure,
                'temperature_K': result.isa.temperature,
                'temperature_C': round(result.isa.temperature - 273.15, 2)
            },
            'difference_percent': result.difference_percent,
            'recommended_model': result.recommended
        }
        print(json.dumps(output, indent=2))
    else:
        result = get_density_at_altitude(args.altitude, args.model)
        output = {
            'altitude_m': result.altitude_m,
            'model': args.model,
            'density_kg_m3': result.density,
            'density_ratio': result.density_ratio
        }
        if result.pressure:
            output['pressure_Pa'] = result.pressure
            output['temperature_K'] = result.temperature
            output['temperature_C'] = round(result.temperature - 273.15, 2)
        print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
