"""
Convection heat transfer derating module.

Calculates the derating factors for convection coefficient and fan cooling
capacity at reduced air densities (high altitude).
"""

import argparse
import json
from dataclasses import dataclass
from typing import Dict, Optional

from utils import validate_range


@dataclass
class DeratingResult:
    """Result of convection derating calculation."""
    density_ratio: float          # ρ/ρ₀
    h_natural_ratio: float        # Natural convection coefficient ratio
    h_forced_ratio: float         # Forced convection coefficient ratio
    mass_flow_ratio: float        # Mass flow ratio (for fans)
    fan_cfm_ratio: float          # Fan volumetric flow ratio
    fan_derating_percent: float   # Fan cooling capacity derating %


# Empirical exponents for convection correlation
# Natural convection: h ∝ (ρ²)^0.25 ≈ ρ^0.5 (for buoyancy-driven)
# Forced convection: h ∝ ρ^0.5 to ρ^0.8 depending on flow regime
NATURAL_CONVECTION_EXP = 0.5     # Conservative estimate
FORCED_CONVECTION_EXP = 0.65     # Typical for turbulent flow


def calculate_derating(
    density_ratio: float,
    natural_exp: float = NATURAL_CONVECTION_EXP,
    forced_exp: float = FORCED_CONVECTION_EXP
) -> DeratingResult:
    """
    Calculate convection derating factors based on density ratio.

    Natural Convection:
        h ∝ (ρ² × β × g × ΔT × L³ / μ²)^0.25
        Simplified: h_ratio ≈ ρ_ratio^n, where n ≈ 0.5

    Forced Convection (turbulent):
        Nu ∝ Re^0.8 ∝ (ρ × V × L / μ)^0.8
        h_ratio ≈ ρ_ratio^n, where n ≈ 0.65-0.8

    Fan Cooling:
        - Volumetric flow (CFM) remains ~constant at altitude
        - Mass flow: ṁ_ratio = ρ_ratio
        - Heat removal: Q = ṁ × Cp × ΔT, so Q_ratio ≈ ρ_ratio

    Args:
        density_ratio: Air density ratio (ρ/ρ₀), typically 0-1
        natural_exp: Exponent for natural convection (default 0.5)
        forced_exp: Exponent for forced convection (default 0.65)

    Returns:
        DeratingResult with various derating factors
    """
    validate_range(density_ratio, 0.01, 1.5, "Density ratio")

    # Natural convection coefficient ratio
    h_natural_ratio = density_ratio ** natural_exp

    # Forced convection coefficient ratio
    h_forced_ratio = density_ratio ** forced_exp

    # Mass flow ratio (fans move same volume, less mass)
    mass_flow_ratio = density_ratio

    # Fan volumetric flow ratio (approximately constant)
    # Modern fans maintain CFM fairly well at altitude due to speed control
    fan_cfm_ratio = 1.0  # Simplified assumption

    # Fan cooling capacity derating
    # Q_fan ∝ ρ × CFM × ΔT, so derating = 1 - ρ_ratio
    fan_derating_percent = (1 - density_ratio) * 100

    return DeratingResult(
        density_ratio=round(density_ratio, 6),
        h_natural_ratio=round(h_natural_ratio, 6),
        h_forced_ratio=round(h_forced_ratio, 6),
        mass_flow_ratio=round(mass_flow_ratio, 6),
        fan_cfm_ratio=fan_cfm_ratio,
        fan_derating_percent=round(fan_derating_percent, 2)
    )


def calculate_forced_convection_detail(
    density_ratio: float,
    velocity_ratio: float = 1.0,
    characteristic_length_m: float = 0.1,
    h_sea_level: float = 50.0
) -> Dict:
    """
    Calculate detailed forced convection parameters.

    Uses Dittus-Boelter correlation for turbulent flow:
        Nu = 0.023 × Re^0.8 × Pr^0.4

    Args:
        density_ratio: ρ/ρ₀
        velocity_ratio: V/V₀ (fan speed ratio)
        characteristic_length_m: Characteristic length in m
        h_sea_level: Convection coefficient at sea level in W/(m²·K)

    Returns:
        Dictionary with detailed forced convection parameters
    """
    # Reynolds number scales with ρ × V
    re_ratio = density_ratio * velocity_ratio

    # Nusselt number ratio (Nu ∝ Re^0.8)
    nu_ratio = re_ratio ** 0.8

    # h = Nu × k / L, so h_ratio = Nu_ratio
    h_ratio = nu_ratio
    h_altitude = h_sea_level * h_ratio

    return {
        'reynolds_ratio': round(re_ratio, 6),
        'nusselt_ratio': round(nu_ratio, 6),
        'h_ratio': round(h_ratio, 6),
        'h_sea_level_W_m2K': h_sea_level,
        'h_altitude_W_m2K': round(h_altitude, 3)
    }


def calculate_natural_convection_detail(
    density_ratio: float,
    temperature_diff_K: float = 40.0,
    characteristic_length_m: float = 0.2,
    h_sea_level: float = 10.0
) -> Dict:
    """
    Calculate detailed natural convection parameters.

    Uses simplified correlation:
        Nu ∝ (Gr × Pr)^0.25
        Gr ∝ ρ² × β × g × ΔT × L³ / μ²

    Simplified for density effect: h_ratio ≈ ρ^0.5

    Args:
        density_ratio: ρ/ρ₀
        temperature_diff_K: Surface-to-ambient temperature difference
        characteristic_length_m: Characteristic length in m
        h_sea_level: Convection coefficient at sea level in W/(m²·K)

    Returns:
        Dictionary with detailed natural convection parameters
    """
    # Grashof number scales with ρ²
    gr_ratio = density_ratio ** 2

    # Nusselt number ratio (Nu ∝ Gr^0.25)
    nu_ratio = gr_ratio ** 0.25  # = density_ratio^0.5

    # h ratio
    h_ratio = nu_ratio
    h_altitude = h_sea_level * h_ratio

    # Effective temperature difference (buoyancy reduced at altitude)
    effective_delta_t = temperature_diff_K * (density_ratio ** 0.5)

    return {
        'grashof_ratio': round(gr_ratio, 6),
        'nusselt_ratio': round(nu_ratio, 6),
        'h_ratio': round(h_ratio, 6),
        'h_sea_level_W_m2K': h_sea_level,
        'h_altitude_W_m2K': round(h_altitude, 3),
        'effective_delta_T_K': round(effective_delta_t, 2)
    }


def get_altitude_derating_table(
    altitudes_m: list = None
) -> Dict[int, Dict]:
    """
    Generate derating table for common altitudes.

    Args:
        altitudes_m: List of altitudes in meters

    Returns:
        Dictionary mapping altitude to derating values
    """
    if altitudes_m is None:
        altitudes_m = [0, 1000, 2000, 3000, 4000, 5000]

    from altitude_density import isa_model

    table = {}
    for alt in altitudes_m:
        density_result = isa_model(alt)
        derating = calculate_derating(density_result.density_ratio)

        table[alt] = {
            'density_kg_m3': density_result.density,
            'density_ratio': derating.density_ratio,
            'natural_convection_ratio': derating.h_natural_ratio,
            'forced_convection_ratio': derating.h_forced_ratio,
            'fan_mass_flow_ratio': derating.mass_flow_ratio,
            'fan_derating_percent': derating.fan_derating_percent
        }

    return table


def main():
    """CLI interface for convection derating calculation."""
    parser = argparse.ArgumentParser(
        description='Calculate convection derating factors'
    )
    parser.add_argument('--density-ratio', type=float,
                        help='Density ratio (ρ/ρ₀)')
    parser.add_argument('--altitude', type=float,
                        help='Altitude in meters (alternative to density-ratio)')
    parser.add_argument('--natural-exp', type=float, default=0.5,
                        help='Exponent for natural convection')
    parser.add_argument('--forced-exp', type=float, default=0.65,
                        help='Exponent for forced convection')
    parser.add_argument('--table', action='store_true',
                        help='Generate derating table')

    args = parser.parse_args()

    if args.table:
        result = get_altitude_derating_table()
        print(json.dumps(result, indent=2))
        return

    if args.altitude is not None:
        from altitude_density import isa_model
        density_result = isa_model(args.altitude)
        density_ratio = density_result.density_ratio
    elif args.density_ratio is not None:
        density_ratio = args.density_ratio
    else:
        parser.error("Either --density-ratio or --altitude is required")

    result = calculate_derating(
        density_ratio=density_ratio,
        natural_exp=args.natural_exp,
        forced_exp=args.forced_exp
    )

    output = {
        'density_ratio': result.density_ratio,
        'natural_convection': {
            'h_ratio': result.h_natural_ratio,
            'derating_percent': round((1 - result.h_natural_ratio) * 100, 2)
        },
        'forced_convection': {
            'h_ratio': result.h_forced_ratio,
            'derating_percent': round((1 - result.h_forced_ratio) * 100, 2)
        },
        'fan_cooling': {
            'mass_flow_ratio': result.mass_flow_ratio,
            'derating_percent': result.fan_derating_percent
        }
    }

    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
