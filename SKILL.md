---
name: outdoor-thermal-load
description: |
  Outdoor environmental thermal load quantification tool for IP65 enclosure thermal design.
  Use when the user needs to:
  (1) Calculate solar radiation heat load on outdoor enclosures
  (2) Compute altitude derating for air density and convection
  (3) Generate thermal simulation input parameters for Flotherm/Icepak
  (4) Quantify environmental boundary conditions for outdoor energy storage inverters

  Triggers: solar loading, altitude derating, outdoor thermal, enclosure heat load, IP65 thermal design,
  sun radiation calculation, air density altitude, convection coefficient, thermal derating factor.
---

# Outdoor Thermal Load Quantification Skill

## Overview

This skill helps thermal/mechanical engineers quantify environmental heat loads for outdoor IP65 die-cast aluminum enclosures. It converts ambiguous environmental boundary conditions into precise wattage (W) and derating coefficients for thermal simulation inputs.

## Workflow

### Step 1: Collect Parameters

Use structured form to collect:

**Enclosure Parameters:**
| Parameter | Unit | Example |
|-----------|------|---------|
| Length (L) | mm | 500 |
| Width (W) | mm | 400 |
| Height (H) | mm | 200 |

**Surface Coating:**
- Select from built-in database OR provide custom values
- Built-in options: See [references/material-database.md](references/material-database.md)

**Environmental Parameters:**
| Parameter | Unit | Example |
|-----------|------|---------|
| Altitude | m | 3000 |
| Temperature Range | °C | -20 ~ 55 |
| Solar Irradiance | W/m² | 1000 |
| Exposed Faces | - | top, side_south |

**Calculation Options:**
- Altitude model: exponential / ISA / both
- Output language: CN / EN

### Step 2: Execute Python Calculation

Run the main analysis script:

```bash
python scripts/thermal_analysis.py --config <json_config>
```

Or call individual modules for specific calculations:
- `scripts/solar_radiation.py` - Solar load calculation
- `scripts/altitude_density.py` - Air density at altitude
- `scripts/convection_derating.py` - Convection derating factors

### Step 3: Generate Report

Output a traceable Markdown report including:
- Input parameters summary
- Calculation formulas with references
- Intermediate variables
- Final results in W and %
- Thermal simulation parameter recommendations

## Script Reference

| Script | Function | Key Output |
|--------|----------|------------|
| `solar_radiation.py` | Calculate absorbed solar heat | Q_solar (W) |
| `altitude_density.py` | Air density at altitude | ρ (kg/m³), ρ/ρ₀ ratio |
| `convection_derating.py` | Convection derating | h_ratio, mass_flow_ratio |
| `thermal_analysis.py` | Full analysis orchestration | Complete report dict |

## Reference Documents

- **Physics Formulas**: [references/physics-formulas.md](references/physics-formulas.md) - Equations and derivations
- **Material Database**: [references/material-database.md](references/material-database.md) - Coating α/ε values
- **Standards**: [references/standards.md](references/standards.md) - ISA atmosphere, environmental classes

## Output Template

Generate report in this structure:

```markdown
# 环境热负载物理量化指导书
# Environmental Thermal Load Quantification Report

## 1. 输入参数 / Input Parameters
[Enclosure dims, coating, altitude, temp range, irradiance]

## 2. 太阳辐射热负载 / Solar Radiation Load
- 计算公式 / Formula
- 中间变量 / Intermediate Values
- 结果 / Result: Q_solar = XX W

## 3. 高海拔降额分析 / Altitude Derating Analysis
- 空气密度 / Air Density
- 对流系数衰减 / Convection Derating
- 风扇能力衰减 / Fan Derating

## 4. 环境温度影响 / Ambient Temperature Impact
- 换热温差变化 / Delta-T Analysis

## 5. 热仿真参数建议 / Thermal Simulation Parameters
[Flotherm/Icepak ready values]

## 6. 附录 / Appendix
- 公式来源 / Formula References
- 假设条件 / Assumptions
```

## Language Support

All outputs support bilingual (CN/EN) format. Key terms:
- 太阳辐射 / Solar Radiation
- 吸收率 / Absorptivity (α)
- 发射率 / Emissivity (ε)
- 海拔 / Altitude
- 空气密度 / Air Density (ρ)
- 对流换热系数 / Convection Coefficient (h)
- 降额 / Derating
