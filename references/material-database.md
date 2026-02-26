# Material Database / 材料数据库

Surface coating properties for outdoor enclosures.
户外机箱表面涂层属性。

## Table of Contents / 目录

1. [Solar Absorptivity (α) / 太阳吸收率](#1-solar-absorptivity-α--太阳吸收率)
2. [Thermal Emissivity (ε) / 热发射率](#2-thermal-emissivity-ε--热发射率)
3. [Coating Database / 涂层数据库](#3-coating-database--涂层数据库)
4. [Selection Guide / 选型指南](#4-selection-guide--选型指南)

---

## 1. Solar Absorptivity (α) / 太阳吸收率

**Definition / 定义:**
Ratio of absorbed solar radiation to incident solar radiation (0.3-2.5 μm spectrum).
吸收的太阳辐射与入射太阳辐射之比（0.3-2.5 μm 光谱）。

**Key Factors / 关键因素:**
- Color (darker = higher α) / 颜色（越深α越高）
- Surface finish (matte = higher α) / 表面处理（哑光α更高）
- Material composition / 材料成分

---

## 2. Thermal Emissivity (ε) / 热发射率

**Definition / 定义:**
Ratio of emitted thermal radiation to blackbody radiation (5-50 μm spectrum).
发射的热辐射与黑体辐射之比（5-50 μm 光谱）。

**Key Factors / 关键因素:**
- Surface roughness / 表面粗糙度
- Oxidation state / 氧化状态
- Coating type / 涂层类型

**Note / 注:** α and ε are wavelength-dependent and can differ significantly!
α和ε与波长相关，可能有显著差异！

---

## 3. Coating Database / 涂层数据库

### 3.1 Powder Coatings / 粉末喷涂

| ID | Coating Type / 涂层类型 | Color / 颜色 | α | ε | Notes / 备注 |
|----|------------------------|-------------|---|---|--------------|
| PC-01 | Powder Coat | Black Matte / 黑色哑光 | 0.95 | 0.90 | High absorption, avoid / 高吸收，避免 |
| PC-02 | Powder Coat | Black Glossy / 黑色亮光 | 0.92 | 0.85 | High absorption / 高吸收 |
| PC-03 | Powder Coat | Dark Gray / 深灰 | 0.80 | 0.88 | Moderate absorption / 中等吸收 |
| PC-04 | Powder Coat | Medium Gray / 中灰 | 0.65 | 0.87 | Balanced / 平衡 |
| PC-05 | Powder Coat | Light Gray / 浅灰 | 0.55 | 0.86 | Good balance / 良好平衡 |
| PC-06 | Powder Coat | White / 白色 | 0.30 | 0.85 | Low absorption, recommended / 低吸收，推荐 |
| PC-07 | Powder Coat | Beige / 米色 | 0.35 | 0.85 | Good for hot climates / 适用于炎热气候 |

### 3.2 Anodized Aluminum / 阳极氧化铝

| ID | Coating Type / 涂层类型 | Color / 颜色 | α | ε | Notes / 备注 |
|----|------------------------|-------------|---|---|--------------|
| AN-01 | Anodized (Clear) / 本色 | Natural / 本色 | 0.30 | 0.35 | Low ε, limited radiation / 低ε，辐射有限 |
| AN-02 | Anodized (Black) / 黑色 | Black / 黑色 | 0.85 | 0.85 | High α, good ε / 高α，良好ε |
| AN-03 | Anodized (Hard Coat) / 硬质 | Natural / 本色 | 0.35 | 0.40 | Durable, moderate properties / 耐用，中等属性 |

### 3.3 Paint Coatings / 油漆涂层

| ID | Coating Type / 涂层类型 | Color / 颜色 | α | ε | Notes / 备注 |
|----|------------------------|-------------|---|---|--------------|
| PT-01 | Enamel Paint / 珐琅漆 | Black / 黑色 | 0.95 | 0.92 | High absorption / 高吸收 |
| PT-02 | Enamel Paint / 珐琅漆 | White / 白色 | 0.25 | 0.90 | Best for solar reflection / 太阳反射最佳 |
| PT-03 | Acrylic Paint / 丙烯酸漆 | Light Gray / 浅灰 | 0.50 | 0.88 | Common industrial / 常见工业用 |
| PT-04 | Heat-Resistant Paint / 耐热漆 | Aluminum / 银色 | 0.50 | 0.45 | High-temp use, low ε / 高温使用，低ε |

### 3.4 Specialty Coatings / 特殊涂层

| ID | Coating Type / 涂层类型 | Color / 颜色 | α | ε | Notes / 备注 |
|----|------------------------|-------------|---|---|--------------|
| SP-01 | Solar Reflective / 太阳反射 | White / 白色 | 0.20 | 0.90 | Optimized for solar rejection / 优化太阳反射 |
| SP-02 | Low-IR Emissivity / 低红外发射 | Silver / 银色 | 0.45 | 0.20 | Reduces radiative loss / 减少辐射损失 |
| SP-03 | Selective Surface / 选择性表面 | Custom / 定制 | 0.15 | 0.90 | Solar thermal applications / 太阳能热应用 |

### 3.5 Uncoated Metals / 未涂层金属

| ID | Material / 材料 | Surface / 表面 | α | ε | Notes / 备注 |
|----|----------------|---------------|---|---|--------------|
| UM-01 | Aluminum / 铝 | Polished / 抛光 | 0.10 | 0.05 | Very low, reflectivity issues / 极低，反射问题 |
| UM-02 | Aluminum / 铝 | Oxidized / 氧化 | 0.35 | 0.15 | Natural aging / 自然老化 |
| UM-03 | Steel / 钢 | Polished / 抛光 | 0.35 | 0.10 | Low ε / 低ε |
| UM-04 | Steel / 钢 | Rusty / 生锈 | 0.85 | 0.80 | Poor appearance / 外观差 |
| UM-05 | Die-cast Al / 压铸铝 | As-cast / 铸态 | 0.40 | 0.15 | Typical IP65 enclosure / 典型IP65机箱 |

---

## 4. Selection Guide / 选型指南

### 4.1 For Hot Climates (High Solar Load) / 炎热气候（高太阳负载）

**Recommended / 推荐:**
- PC-06 (White Powder Coat) - α=0.30, ε=0.85
- SP-01 (Solar Reflective) - α=0.20, ε=0.90
- PC-05 (Light Gray) - α=0.55, ε=0.86

**Avoid / 避免:**
- PC-01 (Black Matte) - α=0.95
- AN-02 (Black Anodized) - α=0.85

### 4.2 For Cold Climates / 寒冷气候

**Consider / 考虑:**
- Darker colors for passive solar gain / 较深颜色以获得被动太阳增益
- Balance with summer overheating / 与夏季过热平衡

### 4.3 For High Altitude / 高海拔

**Key Considerations / 关键考虑:**
- Solar irradiance is ~10-15% higher at 3000m / 3000米处太阳辐照度高10-15%
- UV degradation of coatings faster / 涂层UV退化更快
- Powder coatings recommended for durability / 推荐粉末喷涂以获得耐久性

### 4.4 Custom Coating Input / 自定义涂层输入

When using custom coatings, measure or obtain from manufacturer:
使用自定义涂层时，测量或从制造商获取：

```
α (Solar Absorptivity): _____ (0.0 - 1.0)
ε (Thermal Emissivity): _____ (0.0 - 1.0)
```

---

## API Usage / API用法

```python
# Example: Get coating properties by ID
coating = get_coating("PC-05")
# Returns: {"alpha": 0.55, "epsilon": 0.86, "name": "Light Gray Powder Coat"}

# Example: Custom coating
custom = {"alpha": 0.45, "epsilon": 0.88, "name": "Custom Coating"}
```

---

## References / 参考文献

1. NASA Technical Report: Solar Absorptivity and Thermal Emissivity
2. ASHRAE Handbook - Fundamentals
3. Manufacturer datasheets (AkzoNobel, PPG, Axalta)
4. MIL-STD-810 - Environmental Engineering Considerations
