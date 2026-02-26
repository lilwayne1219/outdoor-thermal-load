"""
Solar radiation heat load calculation module.

Calculates the heat absorbed by an outdoor enclosure due to solar radiation.
"""
"""
argparse、json、dataclass、typing 均为 Python 标准库。
utils 是自定义工具模块（需自行实现或提供）：

    calculate_surface_area(length_mm, width_mm, height_mm, face)：根据箱体长、宽、高（mm）和面名称（如 'top'、'front'）计算该面的面积（m²）。

    validate_range(value, min_val, max_val, name)：验证数值是否在指定范围内，否则抛出异常。
"""

import argparse
import json
from dataclasses import dataclass
from typing import List, Dict, Tuple

from utils import calculate_surface_area, validate_range


@dataclass
class SolarLoadResult:
    """Result of solar load calculation."""
    Q_solar: float              # Total absorbed solar heat in W
    total_area: float           # Total irradiated area in m²
    irradiance: float           # Solar irradiance in W/m²
    alpha: float                # Solar absorptivity
    area_breakdown: Dict[str, float]    # Area per face in m²
    heat_breakdown: Dict[str, float]    # 每个面吸收的热量 (W)


def calculate_solar_load(
    length_mm: float,
    width_mm: float,
    height_mm: float,
    alpha: float,
    irradiance: float = 1000.0,
    exposed_faces: List[str] = None
) -> SolarLoadResult:   # 返回值类型注解，用于标明函数返回的是SolarLoadResult类型的数据，提高代码可读性和可维护性，配合类型检查工具使用。
    """
    Calculate solar radiation heat load on an enclosure.

    Formula: Q_solar = I × A × α
    Where:
        Q_solar = Absorbed solar heat (W)
        I = Solar irradiance (W/m²)
        A = Irradiated surface area (m²)
        α = Solar absorptivity (0-1)

    Args:
        length_mm, width_mm, height_mm: Enclosure dimensions in mm
        alpha: Solar absorptivity of surface coating (0-1)
        irradiance: Solar irradiance in W/m² (default 1000 for peak noon)
        exposed_faces: List of faces exposed to sunlight
                       Options: 'top', 'front', 'back', 'side_left', 'side_right',
                               'side_north', 'side_south', 'side_east', 'side_west'
                       Default: ['top']

    Returns:
        SolarLoadResult with calculated values and breakdowns
    """
    # Validate inputs
    validate_range(alpha, 0, 1, "Solar absorptivity (alpha)")
    validate_range(irradiance, 0, 1400, "Solar irradiance")  # Max ~1361 W/m² outside atmosphere

    if exposed_faces is None or len(exposed_faces) == 0:
        exposed_faces = ['top']

    # Normalize face names
    exposed_faces = [f.lower().strip() for f in exposed_faces]

    # Calculate area and heat for each exposed face
    area_breakdown = {}
    heat_breakdown = {}
    total_area = 0.0
    total_heat = 0.0

    for face in exposed_faces:
        area = calculate_surface_area(length_mm, width_mm, height_mm, face)
        heat = irradiance * area * alpha

        area_breakdown[face] = round(area, 6)
        heat_breakdown[face] = round(heat, 3)

        total_area += area
        total_heat += heat

    return SolarLoadResult(
        Q_solar=round(total_heat, 3),
        total_area=round(total_area, 6),
        irradiance=irradiance,
        alpha=alpha,
        area_breakdown=area_breakdown,
        heat_breakdown=heat_breakdown
    )


def calculate_effective_irradiance(
    base_irradiance: float,
    tilt_angle: float = 0,
    azimuth_angle: float = 0,
    latitude: float = 0,
    solar_noon: bool = True
) -> float:
    """
    Calculate effective irradiance considering orientation.

    For vertical surfaces at solar noon, effective irradiance is reduced
    due to incident angle.

    Args:
        base_irradiance: Normal irradiance (W/m²)
        tilt_angle: Surface tilt from horizontal (degrees), 0=horizontal, 90=vertical
        azimuth_angle: Surface azimuth (degrees), 0=South
        latitude: Site latitude (degrees)
        solar_noon: Whether calculation is for solar noon

    Returns:
        Effective irradiance in W/m²
    """
    import math

    if solar_noon and tilt_angle == 0:
        # Horizontal surface at solar noon receives full irradiance
        return base_irradiance

    # Simplified model for vertical surfaces at noon
    # cos(incident_angle) ≈ cos(latitude) for south-facing vertical surface
    if tilt_angle >= 85:  # Nearly vertical
        # Assume south-facing for conservative estimate
        incident_cos = abs(math.cos(math.radians(latitude)))
        return base_irradiance * incident_cos

    # For tilted surfaces, use simplified model
    tilt_rad = math.radians(tilt_angle)
    effective = base_irradiance * math.cos(tilt_rad)

    return max(0, effective)


def main():
    """CLI interface for solar radiation calculation."""
    parser = argparse.ArgumentParser(
        description='Calculate solar radiation heat load on an enclosure'
    )
    parser.add_argument('--length', type=float, required=True, help='Length in mm')
    parser.add_argument('--width', type=float, required=True, help='Width in mm')
    parser.add_argument('--height', type=float, required=True, help='Height in mm')
    parser.add_argument('--alpha', type=float, required=True,
                        help='Solar absorptivity (0-1)')
    parser.add_argument('--irradiance', type=float, default=1000,
                        help='Solar irradiance in W/m² (default: 1000)')
    parser.add_argument('--faces', type=str, default='top',
                        help='Comma-separated exposed faces (default: top)')

    args = parser.parse_args()

    faces = [f.strip() for f in args.faces.split(',')]

    result = calculate_solar_load(
        length_mm=args.length,
        width_mm=args.width,
        height_mm=args.height,
        alpha=args.alpha,
        irradiance=args.irradiance,
        exposed_faces=faces
    )

    output = {
        'Q_solar_W': result.Q_solar,
        'total_area_m2': result.total_area,
        'irradiance_W_m2': result.irradiance,
        'alpha': result.alpha,
        'area_breakdown_m2': result.area_breakdown,
        'heat_breakdown_W': result.heat_breakdown
    }

    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
