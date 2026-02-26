# Physics Formulas Reference / 物理公式参考

## Table of Contents / 目录

1. [Solar Radiation / 太阳辐射](#1-solar-radiation--太阳辐射)
2. [Altitude Air Density / 海拔空气密度](#2-altitude-air-density--海拔空气密度)
3. [Convection Heat Transfer / 对流换热](#3-convection-heat-transfer--对流换热)
4. [Thermal Radiation / 热辐射](#4-thermal-radiation--热辐射)

---

## 1. Solar Radiation / 太阳辐射

### 1.1 Basic Solar Load Formula / 基础太阳负载公式

**Formula / 公式:**
$$Q_{solar} = I \times A \times \alpha$$

**Where / 其中:**
| Symbol | EN | CN | Unit |
|--------|-----|-----|------|
| Q_solar | Absorbed solar heat | 吸收的太阳热量 | W |
| I | Solar irradiance | 太阳辐照度 | W/m² |
| A | Irradiated surface area | 受照面积 | m² |
| α | Solar absorptivity | 太阳吸收率 | - |

**Typical Values / 典型值:**
- I = 1000 W/m² (Peak noon, clear sky / 正午晴朗)
- I = 800 W/m² (Average daytime / 白天平均)
- I = 1361 W/m² (Solar constant, outside atmosphere / 太阳常数)

### 1.2 Effective Irradiance on Tilted Surfaces / 倾斜面有效辐照度

**Formula / 公式:**
$$I_{eff} = I_0 \times \cos(\theta)$$

**Where / 其中:**
- θ = Incident angle from normal / 入射角
- For vertical surface at noon: cos(θ) ≈ cos(latitude) / 垂直面正午时

### 1.3 Multi-Surface Solar Load / 多表面太阳负载

**Formula / 公式:**
$$Q_{total} = \sum_{i=1}^{n} I_i \times A_i \times \alpha$$

---

## 2. Altitude Air Density / 海拔空气密度

### 2.1 Exponential Model (Engineering Approximation) / 指数模型（工程近似）

**Formula / 公式:**
$$\rho = \rho_0 \times (1 - 2.256 \times 10^{-5} \times H)^{5.256}$$

**Where / 其中:**
| Symbol | EN | CN | Value |
|--------|-----|-----|-------|
| ρ | Air density at altitude | 海拔处空气密度 | kg/m³ |
| ρ₀ | Sea level density | 海平面密度 | 1.225 kg/m³ |
| H | Altitude | 海拔 | m |

**Valid Range / 适用范围:** 0 - 11,000 m (Troposphere / 对流层)

### 2.2 ISA (International Standard Atmosphere) / 国际标准大气

**Temperature Lapse / 温度递减:**
$$T = T_0 - L \times H$$

**Pressure / 气压:**
$$P = P_0 \times \left(\frac{T}{T_0}\right)^{\frac{g}{R \times L}}$$

**Density / 密度:**
$$\rho = \frac{P}{R \times T}$$

**Constants / 常数:**
| Symbol | Value | Description |
|--------|-------|-------------|
| T₀ | 288.15 K | Sea level temperature (15°C) |
| P₀ | 101325 Pa | Sea level pressure |
| L | 0.0065 K/m | Temperature lapse rate |
| g | 9.80665 m/s² | Gravitational acceleration |
| R | 287.05 J/(kg·K) | Specific gas constant for air |

### 2.3 Density Ratio / 密度比

$$\frac{\rho}{\rho_0} = \text{Derating factor for convection}$$

**Reference Table / 参考表:**
| Altitude (m) | ρ (kg/m³) | ρ/ρ₀ |
|-------------|-----------|------|
| 0 | 1.225 | 1.000 |
| 1000 | 1.112 | 0.908 |
| 2000 | 1.007 | 0.822 |
| 3000 | 0.909 | 0.742 |
| 4000 | 0.819 | 0.669 |
| 5000 | 0.736 | 0.601 |

---

## 3. Convection Heat Transfer / 对流换热

### 3.1 Newton's Law of Cooling / 牛顿冷却定律

$$Q = h \times A \times (T_s - T_\infty)$$

**Where / 其中:**
| Symbol | EN | CN | Unit |
|--------|-----|-----|------|
| Q | Heat transfer rate | 热传递速率 | W |
| h | Convection coefficient | 对流换热系数 | W/(m²·K) |
| A | Surface area | 表面积 | m² |
| T_s | Surface temperature | 表面温度 | K or °C |
| T_∞ | Ambient temperature | 环境温度 | K or °C |

### 3.2 Natural Convection Derating / 自然对流降额

**Correlation / 关联式:**
$$h \propto \rho^{0.5}$$

**Derating Formula / 降额公式:**
$$\frac{h_{alt}}{h_0} = \left(\frac{\rho_{alt}}{\rho_0}\right)^{0.5}$$

**Physical Basis / 物理基础:**
Grashof number: Gr ∝ ρ² → Nu ∝ Gr^0.25 → h ∝ ρ^0.5

### 3.3 Forced Convection Derating / 强迫对流降额

**Dittus-Boelter Correlation / 关联式:**
$$Nu = 0.023 \times Re^{0.8} \times Pr^{0.4}$$

**Derating Formula / 降额公式:**
$$\frac{h_{alt}}{h_0} = \left(\frac{\rho_{alt}}{\rho_0}\right)^{n}, \quad n \approx 0.65 \sim 0.8$$

### 3.4 Fan Cooling Derating / 风扇冷却降额

**Mass Flow / 质量流量:**
$$\dot{m} = \rho \times \dot{V}$$

**Heat Removal / 散热量:**
$$Q = \dot{m} \times C_p \times \Delta T$$

**Derating / 降额:**
$$\frac{Q_{alt}}{Q_0} = \frac{\rho_{alt}}{\rho_0}$$

**Note / 注:** Fan CFM (volumetric flow) remains approximately constant at altitude.
风扇体积流量在高海拔近似保持不变。

---

## 4. Thermal Radiation / 热辐射

### 4.1 Stefan-Boltzmann Law / 斯特藩-玻尔兹曼定律

$$Q_{rad} = \sigma \times \epsilon \times A \times (T_s^4 - T_{surr}^4)$$

**Where / 其中:**
| Symbol | EN | Value |
|--------|-----|-------|
| σ | Stefan-Boltzmann constant | 5.67×10⁻⁸ W/(m²·K⁴) |
| ε | Emissivity | 0-1 |
| T_s | Surface temperature | K |
| T_{surr} | Surrounding temperature | K |

### 4.2 Linearized Radiation Coefficient / 线性化辐射系数

$$h_{rad} = \sigma \times \epsilon \times (T_s + T_{surr}) \times (T_s^2 + T_{surr}^2)$$

**Simplified (for small ΔT) / 简化（小温差时）:**
$$h_{rad} \approx 4 \sigma \epsilon T_{avg}^3$$

---

## References / 参考文献

1. ISO 2533:1975 - Standard Atmosphere
2. Incropera, F.P. - Fundamentals of Heat and Mass Transfer
3. Ellison, G.N. - Thermal Computations for Electronics
4. MIL-HDBK-310 - Global Climatic Data
