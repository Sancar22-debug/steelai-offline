# GB 50017-2017 Steel Structures Design — Complete Formula Sheet & Lookup Tables

Reference pack for *Basic Principles of Steel Structures Design* (Zhao Bida, Ruan Weidong, Cheng Xin, Metallurgical Industry Press).

---

## 1. Material Constants & Steel Design Strengths (GB 50017-2017, Table 4.4.1)

- Elastic modulus: **`E = 2.06 × 10^5 N/mm²`** (206,000 MPa)
- Shear modulus: **`G = 7.9 × 10^4 N/mm²`** (79,000 MPa)
- Poisson's ratio: **`ν = 0.30`**
- Density of steel: **`ρ = 7850 kg/m³`** (`γ = 78.5 kN/m³`)
- Thermal expansion coefficient: **`α = 12 × 10^-6 / °C`**
- Steel grade correction factor: **`εk = √(235 / fy)`**
  - Q235 (`fy = 235 MPa`): `εk = 1.000`
  - Q355 / Q345 (`fy = 355 MPa`): `εk = 0.814` (Q345: `0.825`)
  - Q390 (`fy = 390 MPa`): `εk = 0.776`
  - Q420 (`fy = 420 MPa`): `εk = 0.748`

### Base Metal Design Strengths (`N/mm²` = MPa)
| Steel Grade | Thickness `t` (mm) | Tension / Compression / Bending `f` | Shear `fv` | End Bearing `fce` |
| :--- | :--- | :---: | :---: | :---: |
| **Q235** | `t ≤ 16` | **215** | **125** | **325** |
| **Q235** | `16 < t ≤ 40` | **205** | **120** | **325** |
| **Q235** | `40 < t ≤ 60` | **200** | **115** | **325** |
| **Q355 (Q345)** | `t ≤ 16` | **305** (Q345: 310/305) | **175** | **400** |
| **Q355 (Q345)** | `16 < t ≤ 40` | **295** | **170** | **400** |
| **Q355 (Q345)** | `40 < t ≤ 63` | **290** | **165** | **400** |
| **Q390** | `t ≤ 16` | **345** | **200** | **415** |
| **Q420** | `t ≤ 16` | **375** | **215** | **440** |

---

## 2. Weld Design Strengths & Formulas (GB 50017-2017, Chapter 5 / Table 4.4.5)

### Butt (Groove) Weld Strengths (`N/mm²`)
| Steel & Electrode | Thickness `t` | Grade I & II Tension/Comp `ftw, fcw` | Grade III Tension `ftw` | Shear `fvw` |
| :--- | :--- | :---: | :---: | :---: |
| **Q235 (E43)** | `t ≤ 16 mm` | 215 | 185 | 125 |
| **Q235 (E43)** | `16 < t ≤ 40 mm` | 205 | 175 | 120 |
| **Q355 (E50)** | `t ≤ 16 mm` | 305 | 260 | 175 |
| **Q355 (E50)** | `16 < t ≤ 40 mm` | 295 | 250 | 170 |

### Fillet Weld Design Strengths `ffw` (`N/mm²`)
- **E43 electrode (for Q235):** `ffw = 160 N/mm²`
- **E50 electrode (for Q355/Q345):** `ffw = 200 N/mm²`
- **E55 electrode (for Q390/Q420):** `ffw = 220 N/mm²`

### Weld Formulas & Detailing Rules
- Effective throat thickness of fillet weld: **`he = 0.7 hf`**
- Stress amplification factor `βf`:
  - **`βf = 1.22`** for transverse (front) fillet welds under static loads
  - **`βf = 1.00`** for longitudinal (side) fillet welds or dynamic/fatigue loads
- Detailing limits:
  - Minimum leg size: `hf,min = 1.5 √tmax` (mm)
  - Maximum leg size: `hf,max = 1.2 tmin` (general); at rolled plate edge: `hf ≤ t` if `t ≤ 6 mm`, or `hf ≤ t - (1 to 2 mm)` if `t > 6 mm`.
  - Effective length limits: **`8 hf ≤ lw ≤ 60 hf`** (static) or `≤ 40 hf` (dynamic); minimum `lw ≥ 40 mm`.
  - Crater deduction: subtract `2 hf` for a weld without run-on/run-off tabs (or `1 hf` per open end).
- Combined stress checks:
  - Groove weld (I-beam web-flange junction): `√(σ² + 3 τ²) ≤ 1.1 ftw`
  - Fillet weld (combined normal `σf` & shear `τf` on throat): `√((σf / βf)² + τf²) ≤ ffw`
  - Eccentric bracket fillet weld (`V` + `T`): `J = Ix + Iy`, `τT = T ry / J`, `σT = T rx / J`, `σV = V / Σ(he lw)`.
- Reduction factors: Field overhead/poor conditions × `0.90`; single-sided butt weld without backing plate × `0.85`.

---

## 3. Bolted Connections (GB 50017-2017, Chapter 5 / Table 11.4.2)

### Ordinary Bolts (Grade C, commonly Q235 steel)
- Shear: `fvb = 140 N/mm²`, Bearing: `fcb = 305 N/mm²`, Tension: `ftb = 170 N/mm²`.
- Single bolt shear capacity: `Nvb = nv × (π d² / 4) × fvb`
- Single bolt bearing capacity: `Ncb = d × Σt × fcb`
- Single bolt tension capacity: `Ntb = Ae × ftb = (π de² / 4) × ftb` (M20: `de = 17.65 mm`, `Ae = 244.8 mm²`)
- Combined shear + tension (ordinary / bearing-type): `√((Nv / Nvb)² + (Nt / Ntb)²) ≤ 1.0` AND `Nv ≤ Ncb`.

### High-Strength Bolt Pre-Tension `P` (`kN`, Table 11.4.2-2)
| Property Class | M16 | M20 | M22 | M24 | M27 | M30 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Grade 8.8** | 80 | 125 | 150 | 175 | 230 | 280 |
| **Grade 10.9** | 100 | 155 | 190 | 225 | 290 | 355 |

### Anti-Slip Friction Coefficient `μ` (Table 11.4.2-1)
- Shot/grit blasting (quartz sand / cast steel angular sand): `μ = 0.45`
- Sand/shot blasting (iron/steel grit): `μ = 0.40`
- Wire brush / clean rolled surface: `μ = 0.30` (Q235), `0.35` (Q355/Q345)

### High-Strength Bolt Capacity Formulas
- **Friction-type shear capacity:** `Nvb = 0.9 k nf μ P` (standard hole `k = 1.0`, `nf` = number of friction surfaces)
- **Friction-type tension capacity:** `Ntb = 0.8 P`
- **Friction-type combined shear + tension:** `Nv / Nvb + Nt / Ntb ≤ 1.0` (linear interaction!)
- **Net section check at row 1-1 for friction-type splice:** `N' = N - (0.5 N / n) n1`, check `σn = N' / An ≤ f` (and gross section `N / A ≤ f`).
- **Bearing-type high-strength bolt (10.9 grade):** `fvb = 310 N/mm²`, `ftb = 500 N/mm²`, `fcb = 615 N/mm²` (Q345/Q355) or `470 N/mm²` (Q235); combined check `√((Nv / Nvb)² + (Nt / Ntb)²) ≤ 1.0` and `Nv ≤ Ncb / 1.2` (when tension present).

---

## 4. Axially Loaded Members (Chapter 6)

### Tension Members
- Strength (gross yielding & net fracture): `σ = N / An ≤ f` (and `N / (0.7 fu) ≤ An` where applicable).
- Stiffness (allowable slenderness): `λ = l0 / i ≤ [λ]` (typical `[λ] = 300–400`; dynamic `[λ] = 250–350`).

### Compression Members (Columns)
- Strength: `N / An ≤ f`
- Global stability: **`N / (φ A f) ≤ 1.0`** where `φ = f(λ, fy, section class a/b/c/d)`
- Slenderness ratio: **`λ = l0 / i`**, `l0 = μ l`, `i = √(I / A)`. Typical `[λ] = 150` (main columns), `200` (bracing).

### Representative Stability Coefficient `φ` for Q235 (`fy = 235 MPa`, Class b — most welded/rolled H & I sections)
| `λ` | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 | 110 | 120 | 130 | 140 | 150 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Class a** | 0.996 | 0.980 | 0.958 | 0.928 | 0.892 | 0.851 | 0.805 | 0.751 | 0.688 | 0.619 | 0.547 | 0.479 | 0.418 | 0.366 | 0.321 |
| **Class b** | 0.992 | 0.970 | 0.936 | 0.899 | 0.856 | 0.807 | 0.751 | 0.688 | 0.621 | 0.555 | 0.493 | 0.437 | 0.386 | 0.341 | 0.303 |
| **Class c** | 0.988 | 0.959 | 0.916 | 0.864 | 0.807 | 0.746 | 0.681 | 0.616 | 0.553 | 0.494 | 0.440 | 0.391 | 0.348 | 0.310 | 0.277 |

*(Interpolate linearly between table points; for Q355 multiply `λ` by `√(355/235) = 1.229` to read equivalent Q235 curve!)*

### Lattice (Built-Up) Columns (Virtual Axis)
- **Battened column:** `λ0x = √(λx² + λ1²)`; limb slenderness `λ1 = a / i1 ≤ 40` AND `λ1 ≤ 0.5 λmax`.
- **Laced column (double-limb):** `λ0x = √(λx² + 27 A / A1x)` (approx `1.1 λx`); `λ1 ≤ 40` AND `λ1 ≤ 0.7 λmax`; lacing angle `40° ≤ α ≤ 70°`.
- Shear force for lattice web design: `V = (A f / 85) √(fy / 235)`.

### Local Stability Limits (Axial Compression)
- Outstand flange (I/H): `b1 / t ≤ (10 + 0.1 λ) εk` (or Class S3 `13 εk` / Class S4 `15 εk`).
- Web (I/H): `h0 / tw ≤ (25 + 0.5 λ) εk`.

---

## 5. Flexural Members — Beams & Plate Girders (Chapter 7)

### Strength Checks
1. **Bending:** `Mx / (γx Wnx) + My / (γy Wny) ≤ f` (`γx = 1.05`, `γy = 1.20` for I-sections Class S1–S3; `γx = 1.0` for Class S4 or dynamic loads).
2. **Shear:** `τ = V S / (Ix tw) ≤ fv` (approximate for I-beam web: `τ ≈ V / (h0 tw)`).
3. **Local bearing (no bearing stiffener):** `σc = ψ F / (tw lz) ≤ f`, where `lz = a + 5 hy` (interior load) or `a + 2.5 hy` (end support), `hy = t + r` (rolled) or `t + hf` (welded), `ψ = 1.0` static (`1.35` heavy crane).
4. **Combined stress at flange-web junction:** `√(σ² + σc² - σ σc + 3 τ²) ≤ β1 f` (`β1 = 1.1` generally).

### Global Lateral-Torsional Buckling (LTB)
- Check: **`Mx / (φb Wx f) ≤ 1.0`** (use `φ'b` when `φb > 0.6`).
- Elastic-plastic correction: **`φ'b = 1.07 - 0.282 / φb ≤ 1.0`** (whenever `φb > 0.6`).
- General formula (I-section):
  `φb = βb × (4320 / λy²) × (A h / W1x) × [√(1 + (λy t1 / (4.4 h))²) + ηb] × εk²`
  where `αb = I1 / (I1 + I2)`, `ηb = 0.8 (2 αb - 1)` (compression flange wider) or `0` (biaxial symmetric).
- **No LTB check required when:**
  - Rigid slab/deck is firmly connected to compression flange, OR
  - For rolled/welded doubly symmetric I-beam, `l1 / b1` is within code limit (e.g., `l1 / b1 ≤ 13–16` for Q235 depending on load).

### Deflection Limits (SLS — Characteristic / Standard Loads!)
- Simply supported beam under uniform load `qk`: `v = (5 qk l^4) / (384 E Ix) = (5 Mk l²) / (48 E Ix) ≤ [v]`
- Typical limits: Secondary floor beam `[v/l] = 1/250` (total), `1/300` (live); Main beam `[v/l] = 1/400`.

### Plate Girder Web Stiffener Rules (GB 50017)
- `h0 / tw ≤ 80 εk`: No transverse stiffeners needed (except bearing stiffeners at heavy loads/supports).
- `80 εk < h0 / tw ≤ 160 εk`: Configure **transverse intermediate stiffeners** (spacing `a ≤ 2 h0` or `2.5 h0`).
- `h0 / tw > 160 εk`: Configure both **transverse and longitudinal stiffeners** (longitudinal at `h1 ≈ 0.2 h0` to `0.25 h0` from compression flange).

---

## 6. Beam-Columns — Combined Axial & Bending (Chapter 8)

1. **Cross-section strength:**
   `N / An + Mx / (γx Wnx) + My / (γy Wny) ≤ f`
2. **In-plane stability (bending about x-axis):**
   `N / (φx A) + (βmx Mx) / (γx W1x (1 - 0.8 N / N'Ex)) ≤ f`
   where `N'Ex = (π² E A) / (1.1 λx²)` and for no transverse load `βmx = 0.6 + 0.4 (M2 / M1)` (`|M1| ≥ |M2|`, same sign if single curvature).
3. **Out-of-plane stability:**
   `N / (φy A) + η × (βtx Mx) / (φb W1x) ≤ f`
   where `η = 1.0` for closed/H/I-sections (`0.7` for box sections), and approximate `φb = 1.07 - (λy² / 44000) × (fy / 235) ≤ 1.0`.
