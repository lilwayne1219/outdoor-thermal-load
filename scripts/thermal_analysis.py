"""
Main thermal analysis orchestration module.

Combines solar radiation, altitude density, and convection derating
calculations into a comprehensive environmental thermal load analysis.
"""

import argparse
import json
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Literal

from solar_radiation import calculate_solar_load, SolarLoadResult
from altitude_density import get_density_at_altitude, DensityResult, ComparisonResult
from convection_derating import calculate_derating, DeratingResult
from utils import celsius_to_kelvin, RHO0


@dataclass
class EnclosureConfig:
    """Enclosure configuration parameters."""
    length_mm: float
    width_mm: float
    height_mm: float
    alpha: float              # Solar absorptivity
    epsilon: float = 0.85     # Thermal emissivity (for radiation)


@dataclass
class EnvironmentConfig:
    """Environmental configuration parameters."""
    altitude_m: float
    temp_min_c: float
    temp_max_c: float
    irradiance_w_m2: float
    exposed_faces: List[str]
    model: Literal["exponential", "isa", "both"] = "isa"


@dataclass
class ThermalAnalysisResult:
    """Complete thermal analysis result."""
    # Input parameters
    enclosure: Dict
    environment: Dict

    # Solar load results
    solar: Dict

    # Altitude results
    altitude: Dict

    # Derating results
    derating: Dict

    # Temperature impact
    temperature: Dict

    # Summary for simulation
    simulation_params: Dict


def run_full_analysis(
    enclosure: EnclosureConfig,
    environment: EnvironmentConfig,
    h_natural_sea: float = 10.0,
    h_forced_sea: float = 50.0
) -> ThermalAnalysisResult:
    """
    Run complete thermal load analysis.

    Args:
        enclosure: Enclosure configuration
        environment: Environment configuration
        h_natural_sea: Natural convection coefficient at sea level (W/m²K)
        h_forced_sea: Forced convection coefficient at sea level (W/m²K)

    Returns:
        ThermalAnalysisResult with complete analysis
    """
    # 1. Solar radiation calculation
    solar_result = calculate_solar_load(
        length_mm=enclosure.length_mm,
        width_mm=enclosure.width_mm,
        height_mm=enclosure.height_mm,
        alpha=enclosure.alpha,
        irradiance=environment.irradiance_w_m2,
        exposed_faces=environment.exposed_faces
    )

    # 2. Altitude density calculation
    if environment.model == "both":
        altitude_result = get_density_at_altitude(
            environment.altitude_m, model="both"
        )
        # Use ISA for subsequent calculations
        density_ratio = altitude_result.isa.density_ratio
        density_kg_m3 = altitude_result.isa.density
    else:
        altitude_result = get_density_at_altitude(
            environment.altitude_m, model=environment.model
        )
        density_ratio = altitude_result.density_ratio
        density_kg_m3 = altitude_result.density

    # 3. Convection derating calculation
    derating_result = calculate_derating(density_ratio)

    # 4. Calculate altitude-adjusted convection coefficients
    h_natural_alt = h_natural_sea * derating_result.h_natural_ratio
    h_forced_alt = h_forced_sea * derating_result.h_forced_ratio

    # 5. Temperature impact analysis
    temp_min_k = celsius_to_kelvin(environment.temp_min_c)
    temp_max_k = celsius_to_kelvin(environment.temp_max_c)

    # At high temp, delta-T is reduced, affecting heat dissipation
    # Assuming target surface temp ~85°C
    target_surface_c = 85.0
    delta_t_min = target_surface_c - environment.temp_max_c  # Worst case (hot ambient)
    delta_t_max = target_surface_c - environment.temp_min_c  # Best case (cold ambient)

    # 6. Build result dictionaries
    enclosure_dict = {
        'dimensions_mm': {
            'length': enclosure.length_mm,
            'width': enclosure.width_mm,
            'height': enclosure.height_mm
        },
        'alpha': enclosure.alpha,
        'epsilon': enclosure.epsilon,
        'volume_m3': round(enclosure.length_mm * enclosure.width_mm * enclosure.height_mm / 1e9, 6)
    }

    environment_dict = {
        'altitude_m': environment.altitude_m,
        'temperature_range_c': {
            'min': environment.temp_min_c,
            'max': environment.temp_max_c
        },
        'irradiance_w_m2': environment.irradiance_w_m2,
        'exposed_faces': environment.exposed_faces,
        'model_used': environment.model
    }

    solar_dict = {
        'Q_solar_W': solar_result.Q_solar,
        'total_irradiated_area_m2': solar_result.total_area,
        'area_breakdown_m2': solar_result.area_breakdown,
        'heat_breakdown_W': solar_result.heat_breakdown,
        'formula': 'Q_solar = I × A × α',
        'parameters': {
            'I': f"{solar_result.irradiance} W/m²",
            'A': f"{solar_result.total_area} m²",
            'α': str(solar_result.alpha)
        }
    }

    if environment.model == "both" and isinstance(altitude_result, ComparisonResult):
        altitude_dict = {
            'model_comparison': {
                'exponential': {
                    'density_kg_m3': altitude_result.exponential.density,
                    'density_ratio': altitude_result.exponential.density_ratio
                },
                'isa': {
                    'density_kg_m3': altitude_result.isa.density,
                    'density_ratio': altitude_result.isa.density_ratio,
                    'pressure_Pa': altitude_result.isa.pressure,
                    'temperature_K': altitude_result.isa.temperature
                },
                'difference_percent': altitude_result.difference_percent
            },
            'recommended': altitude_result.recommended,
            'used_for_derating': 'isa'
        }
    else:
        altitude_dict = {
            'model': environment.model,
            'density_kg_m3': density_kg_m3,
            'density_ratio': density_ratio,
            'sea_level_density_kg_m3': RHO0
        }
        if altitude_result.pressure:
            altitude_dict['pressure_Pa'] = altitude_result.pressure
            altitude_dict['temperature_K'] = altitude_result.temperature

    derating_dict = {
        'natural_convection': {
            'h_ratio': derating_result.h_natural_ratio,
            'h_sea_level_W_m2K': h_natural_sea,
            'h_altitude_W_m2K': round(h_natural_alt, 3),
            'derating_percent': round((1 - derating_result.h_natural_ratio) * 100, 2)
        },
        'forced_convection': {
            'h_ratio': derating_result.h_forced_ratio,
            'h_sea_level_W_m2K': h_forced_sea,
            'h_altitude_W_m2K': round(h_forced_alt, 3),
            'derating_percent': round((1 - derating_result.h_forced_ratio) * 100, 2)
        },
        'fan_cooling': {
            'mass_flow_ratio': derating_result.mass_flow_ratio,
            'derating_percent': derating_result.fan_derating_percent,
            'note': 'Fan CFM remains approximately constant; cooling capacity reduced proportionally to density'
        }
    }

    temperature_dict = {
        'target_surface_c': target_surface_c,
        'delta_t_analysis': {
            'hot_ambient': {
                'ambient_c': environment.temp_max_c,
                'delta_t_k': delta_t_min,
                'heat_dissipation_factor': round(delta_t_min / delta_t_max, 3) if delta_t_max > 0 else 0
            },
            'cold_ambient': {
                'ambient_c': environment.temp_min_c,
                'delta_t_k': delta_t_max
            }
        },
        'note': 'Hot ambient reduces delta-T, significantly impacting heat dissipation capacity'
    }

    # Simulation parameters summary
    simulation_dict = {
        'flotherm_icepak_inputs': {
            'ambient_temperature_c': {
                'min': environment.temp_min_c,
                'max': environment.temp_max_c,
                'recommended_worst_case': environment.temp_max_c
            },
            'air_density_kg_m3': density_kg_m3,
            'solar_heat_source_W': solar_result.Q_solar,
            'convection_coefficient_W_m2K': {
                'natural': {
                    'sea_level': h_natural_sea,
                    'altitude_adjusted': round(h_natural_alt, 3)
                },
                'forced': {
                    'sea_level': h_forced_sea,
                    'altitude_adjusted': round(h_forced_alt, 3)
                }
            },
            'surface_properties': {
                'absorptivity_alpha': enclosure.alpha,
                'emissivity_epsilon': enclosure.epsilon
            }
        },
        'key_derating_factors': {
            'solar_load_increase_W': solar_result.Q_solar,
            'natural_convection_derating_percent': round((1 - derating_result.h_natural_ratio) * 100, 2),
            'forced_convection_derating_percent': round((1 - derating_result.h_forced_ratio) * 100, 2),
            'fan_cooling_derating_percent': derating_result.fan_derating_percent
        }
    }

    return ThermalAnalysisResult(
        enclosure=enclosure_dict,
        environment=environment_dict,
        solar=solar_dict,
        altitude=altitude_dict,
        derating=derating_dict,
        temperature=temperature_dict,
        simulation_params=simulation_dict
    )


def main():
    """CLI interface for full thermal analysis."""
    parser = argparse.ArgumentParser(
        description='Run complete outdoor thermal load analysis'
    )
    parser.add_argument('--config', type=str,
                        help='Path to JSON configuration file')
    parser.add_argument('--length', type=float, help='Enclosure length in mm')
    parser.add_argument('--width', type=float, help='Enclosure width in mm')
    parser.add_argument('--height', type=float, help='Enclosure height in mm')
    parser.add_argument('--alpha', type=float, help='Solar absorptivity')
    parser.add_argument('--epsilon', type=float, default=0.85, help='Thermal emissivity')
    parser.add_argument('--altitude', type=float, help='Altitude in meters')
    parser.add_argument('--temp-min', type=float, help='Min ambient temperature in °C')
    parser.add_argument('--temp-max', type=float, help='Max ambient temperature in °C')
    parser.add_argument('--irradiance', type=float, default=1000,
                        help='Solar irradiance in W/m²')
    parser.add_argument('--faces', type=str, default='top',
                        help='Comma-separated exposed faces')
    parser.add_argument('--model', type=str, default='isa',
                        choices=['exponential', 'isa', 'both'],
                        help='Altitude model')

    args = parser.parse_args()

    if args.config:
        with open(args.config, 'r', encoding='utf-8') as f:
            config = json.load(f)

        enclosure = EnclosureConfig(**config.get('enclosure', {}))
        environment = EnvironmentConfig(**config.get('environment', {}))
    else:
        required = [args.length, args.width, args.height, args.alpha,
                    args.altitude, args.temp_min, args.temp_max]
        if any(v is None for v in required):
            parser.error("All dimension, alpha, altitude, and temperature args required "
                         "when not using --config")

        enclosure = EnclosureConfig(
            length_mm=args.length,
            width_mm=args.width,
            height_mm=args.height,
            alpha=args.alpha,
            epsilon=args.epsilon
        )

        environment = EnvironmentConfig(
            altitude_m=args.altitude,
            temp_min_c=args.temp_min,
            temp_max_c=args.temp_max,
            irradiance_w_m2=args.irradiance,
            exposed_faces=[f.strip() for f in args.faces.split(',')],
            model=args.model
        )

    result = run_full_analysis(enclosure, environment)

    # Output as JSON with UTF-8 encoding
    import sys
    output = json.dumps(asdict(result), indent=2, ensure_ascii=False)
    sys.stdout.buffer.write(output.encode('utf-8'))
    sys.stdout.buffer.write(b'\n')


if __name__ == '__main__':
    main()
