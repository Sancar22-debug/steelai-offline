# Worked Calculation Examples (Examples 5-1 to 8-3)

Verified full transcription of *Steel Structures Examples 5-1 to 8-3* aligned with *Basic Principles of Steel Structures Design* (Zhao Bida, Ruan Weidong, Cheng Xin) and **GB 50017**.

---

## Example 5-1: I-Section Groove Weld Check under Moment (M) and Shear (V)
**Given / Code values (Appendix 1.3):**
- Groove weld design strengths: `ftw = 260 N/mm²`, `fvw = 175 N/mm²`.
- Section geometry: flange `100 × 12 mm` (top and bottom), web `200 × 10 mm`, total height `h = 224 mm`, `h0 = 200 mm`.
- Loads: `M = 75 kN·m = 75 × 10^6 N·mm`, `V = 250 kN = 250 × 10^3 N`.

**Geometric characteristics of weld section:**
- `Aw = 100 × 12 × 2 + 200 × 10 = 4400 mm²`
- `Iw = (10 × 200³)/12 + 2 × (100 × 12) × 106² = 3363.3 × 10^4 mm^4`
- `Ww = (3363.3 × 10^4) / 112 = 300.3 × 10^3 mm³`
- `Sw = 100 × 12 × 106 + 100 × 10 × 50 = 177.2 × 10^3 mm³`
- `SB = 100 × 12 × 106 = 127.2 × 10^3 mm³`

**Strength Checks:**
1. Maximum normal stress at outer fiber (Point A):
   `σ_max = M / Ww = (75 × 10^6) / (300.3 × 10^3) = 249.8 N/mm² < 260 N/mm²` → **OK**
2. Combined (converted) stress at flange-web junction (Point B):
   - `σB = σ_max × (h0 / h) = 249.8 × (200 / 224) = 223.0 N/mm²`
   - `τB = (V · SB) / (Iw · t) = (250 × 10^3 × 127.2 × 10^3) / (3363.3 × 10^4 × 10) = 94.5 N/mm²`
   - `σ_eq = √(σB² + 3 τB²) = √(223.0² + 3 × 94.5²) = 276.6 N/mm² < 1.1 ftw = 286 N/mm²` → **OK**
3. Shear stress at neutral axis (Point C) is slightly larger than `τB = 94.5`, far smaller than `fvw = 175 MPa`, so no further check needed. **Conclusion: Groove weld meets requirements.**

---

## Example 5-2: Splicing Cover Plate & Fillet Weld Design (Side vs. Three-Sides Surrounding Weld)
**Given:** Main bearing plate Q235B, width `300 mm`, thickness `12 mm`, axial force `N = 650 kN`. Fillet weld `ffw = 160 N/mm²`.

**1. Design cover plates (top & bottom):**
- Retract each side by `20 mm` (`> 2 hf`) → cover plate width `b = 300 - 2 × 20 = 260 mm`.
- Required thickness: `t1 = (300 × 12) / (260 × 2) = 6.92 mm` → adopt **`t1 = 8 mm`**.

**2. Fillet weld leg size limits:**
- `hf,max = min(t1, t0) - (1 to 2 mm) = 8 - (1 to 2) = 6 to 7 mm`.
- For plate thickness `6–12 mm`, `hf,min = 5 mm` → choose **`hf = 6 mm`**.
- Length limits: `8 hf ≤ lw ≤ 60 hf` → `48 mm ≤ lw ≤ 360 mm`.

**3. Option 1 — Side fillet welds only (4 welds):**
- `lw = N / (4 he ffw) + 2 hf = (650 × 10^3) / (4 × 0.7 × 6 × 160) + 12 = 253.8 mm < 60 hf`
- Select `lw = 260 mm ≥ b = 260 mm`.
- Splicing plate length (with `10 mm` gap): `l = 2 lw + 10 = 2 × 260 + 10 = 530 mm`.

**4. Option 2 — Three-sides surrounding weld (2 transverse + 4 side welds):**
- Capacity of two transverse (front) fillet welds (`βf = 1.22`):
  `N' = 2 he lw' βf ffw = 2 × 0.7 × 6 × 260 × 1.22 × 160 × 10^-3 = 426.3 kN`
- Remaining side fillet weld length:
  `lw = (N - N') / (4 he ffw) + hf = (650 - 426.3) × 10^3 / (4 × 0.7 × 6 × 160) + 6 = 89.2 mm < 60 hf`
- Select `lw = 90 mm`. Splicing plate length: `l = 2 × 90 + 10 = 190 mm`.
- **Conclusion:** Three-sides surrounding welding scheme (`190 mm` plate vs `530 mm`) is much more economical.

---

## Example 5-3: Angle Steel Fillet Weld Connection (Limb Back & Limb Tip)
**Given:** Distribution coefficients (Table 5.2): limb back `K1 = 0.65`, limb tip `K2 = 0.35`. Fillet weld `ffw = 160 N/mm²`, `hf = 8 mm`, transverse weld width `125 mm`, limb-back side weld `lw1 = 300 mm`.

1. **Force resisted by two transverse fillet welds (`βf = 1.22`):**
   `N3 = 2 he lw3 βf ffw = 2 × 0.7 × 8 × 125 × 1.22 × 160 × 10^-3 = 273.3 kN`
2. **Force resisted by two side welds at limb back:**
   `N1 = 2 he lw1 ffw = 2 × 0.7 × 8 × (300 - 8) × 160 × 10^-3 = 523.3 kN`
3. **Static balance for total axial capacity `N`:**
   `N1 = K1 N - N3 / 2 = 0.65 N - 273.3 / 2`
   → `N = (523.3 + 273.3 / 2) / 0.65 = 1015.3 kN`
4. **Force resisted by limb tip side welds:**
   `N2 = K2 N - N3 / 2 = 0.35 × 1015.3 - 273.3 / 2 = 218.8 kN`
5. **Required weld length at limb tip:**
   `lw2 = N2 / (2 he ffw) + hf = (218.8 × 10^3) / (2 × 0.7 × 8 × 160) + 8 = 130.0 mm` (satisfies `8 hf ≤ lw ≤ 60 hf`).
- **Result:** Connection capacity `N = 1015.3 kN`, limb-tip weld length `lw2 = 130 mm`.

---

## Example 5-4: Eccentric Bracket C-Shaped Fillet Weld under Shear (V) and Torque (T)
**Given:** Bracket with 3-sided fillet weld (`hf = 8 mm`, `he = 0.7 × 8 = 5.6 mm`), vertical side `l1 = 40 cm`, horizontal top/bottom legs `l2 = 30 cm`, `lw2 = 30 - 0.8 = 29.2 cm`, `F = 217 kN` (note shear line uses `207 kN` / `V = F = 217 kN`), `ffw = 160 N/mm²`.

1. **Centroid of effective weld section:**
   `x0 = (l2 - hf)² / (2(l2 - hf) + l1) = (30 - 0.8)² / (2 × (30 - 0.8) + 40) = 8.7 cm`
2. **Moments of inertia & polar inertia:**
   - `Ix = (1/12) × 0.7 × 0.8 × 40³ + 2 × 0.7 × 0.8 × 29.2 × 20² = 16068.3 cm^4`
   - `Iy = (2/12) × 0.7 × 0.8 × 29.2³ + 2 × 0.7 × 0.8 × 29.2 × (14.6 - 8.7)² + 0.7 × 0.8 × 40 × 8.7² = 5157.5 cm^4`
   - `J = Ix + Iy = 21225.8 cm^4`
   - Distances to critical corner point A: `rx = 20.5 cm`, `ry = 20.0 cm`.
3. **Stresses at Point A:**
   - Torque `T = ((60 - 8.7) F) / 100 = 111.3 kN·m`
   - Horizontal stress from torque: `τ_f^T = (T · ry) / J = (111.3 × 200 × 10^6) / (21225.8 × 10^4) = 104.9 N/mm²`
   - Vertical stress from torque: `σ_f^T = (T · rx) / J = (111.3 × 205 × 10^6) / (21225.8 × 10^4) = 107.5 N/mm²`
   - Direct vertical shear stress: `σ_f^V = V / (Σ he lw) = (207 × 10^3) / (0.7 × 8 × (2 × 292 + 400)) = 39.4 N/mm²`
4. **Combined stress check (`βf = 1.22`):**
   `√(((σ_f^T + σ_f^V) / βf)² + (τ_f^T)²) = √(((107.5 + 39.4) / 1.22)² + 104.9²) = 159.7 N/mm² < ffw = 160 N/mm²` → **OK** (`hf = 8 mm` meets requirement).

---

## Example 5-5: Ordinary C-Grade Bolt Group under Shear and Moment (With vs. Without Support Plate)
**Given (Appendix 1.4):** C-grade ordinary bolts M20 (`d = 20 mm`, `de = 17.65 mm`, `Ae = 2.448 cm²`), `fvb = 140 N/mm²`, `fcb = 305 N/mm²`, `ftb = 170 N/mm²`, `Σt = 18 mm`, `V = 277 kN`, `M = 38.7 kN·m`.

**Single bolt capacities:**
- Shear: `Nvb = nv × (π d² / 4) × fvb = 1 × (π × 2² / 4) × 140 × (1/10) = 43.98 kN`
- Bearing: `Ncb = d · Σt · fcb = 2 × 1.8 × 305 × (1/10) = 109.8 kN`
- Tension: `Ntb = Ae · ftb = 2.448 × 170 × (1/10) = 41.62 kN`

**Case 1: Support plate for installation only (bolts carry shear + tension):**
- Use 10 bolts (5 rows × 2 columns, spacing `80 mm`, `yi = 8, 16, 24, 32 cm` from bottom row).
- Shear per bolt: `Nv = 277 / 10 = 27.7 kN`
- Max tension (row 1): `Nt = (M · y1) / (m Σ yi²) = (38.7 × 32 × 10^2) / (2 × (8² + 16² + 24² + 32²)) = 32.23 kN`
- Interaction check: `√((27.7 / 43.98)² + (32.23 / 41.62)²) = 0.999 ≤ 1.0` and `Nv = 27.7 kN < Ncb = 109.8 kN` → **OK**.

**Case 2: Support plate carries all shear (bolts carry tension only):**
- Reduced to 8 bolts (4 rows × 2 columns, spacing `100 mm`, `yi = 10, 20, 30 cm`).
- Max tension: `Nt = (38.7 × 30 × 10^2) / (2 × (10² + 20² + 30²)) = 41.46 kN < Ntb = 41.62 kN` → **OK**.
- Support plate fillet weld check (`α = 1.35`, `hf = 10 mm`, `l = 200 mm`):
  `τf = (α V) / (he Σ lw) = (1.35 × 277 × 10^3) / (2 × 0.7 × 10 × (200 - 20)) = 148.4 N/mm² < ffw = 160 N/mm²` → **OK**.
- **Conclusion:** Load-bearing support plate cuts required bolts from 10 to 8.

---

## Example 5-6: High-Strength Friction-Type Bolt Splice (8.8-Grade M22, Q345)
**Given:** 8.8-grade M22 bolts (`P = 150 kN`, hole `d0 = 24 mm`), `μ = 0.40`, `nf = 2` (double shear), `k = 1.0`, `n = 12` bolts total (`n1 = 4` bolts in row 1-1), Q345 plate `b = 34 cm`, `t = 2.0 cm`, `f = 295 N/mm²`, axial force `N = 1250 kN`.

1. **Single bolt shear capacity:**
   `Nvb = 0.9 k nf μ P = 0.9 × 1.0 × 2 × 0.4 × 150 = 108 kN` (note: printed check compares `Nv = 1250/12 = 104.17 kN ≤ Nvb`).
2. **Net cross-section check at 1-1 (50% force transferred by friction before bolt row 1-1):**
   - `N' = N - (0.5 N / n) × n1 = 1250 - 0.5 × (1250 / 12) × 4 = 1041.7 kN`
   - `An = t (b - n1 d0) = 2.0 × (34 - 4 × 2.4) = 48.8 cm²`
   - `σn = N' / An = (1041.7 / 48.8) × 10 = 213.5 N/mm² < f = 295 N/mm²` → **OK**.

---

## Example 5-7: High-Strength Bolts under Shear + Moment (Friction-Type vs. Bearing-Type)
**Given:** `V = 300 kN`, `M = 50 kN·m`, 10.9-grade bolts (`μ = 0.40`, `nf = 1`, `k = 1`).

**Option 1 — Friction-type (10 bolts: 2 cols × 5 rows, spacing `80 mm`, symmetric about centroid `yi = ±8, ±16 cm`):**
- `Nt = (50 × 16) / (2 × (2 × 8² + 2 × 16²)) × 100 = 62.5 kN`; `Nv = 300 / 10 = 30 kN`.
- For M20 (`P = 155 kN`): `Nvb = 0.9 × 1 × 1 × 0.4 × 155 = 55.8 kN`, `Ntb = 0.8 P = 124 kN`.
- Check M20: `30/55.8 + 62.5/124 = 0.54 + 0.50 = 1.04 > 1.0` → **Fails!**
- Upgrade to **10.9-grade M22** (`P = 190 kN`, `Nvb = 68.4 kN`, `Ntb = 0.8 × 190 = 152 kN`):
  `30/68.4 + 62.5/152 = 0.44 + 0.41 = 0.85 < 1.0` → **OK**.

**Option 2 — Bearing-type (8 bolts: 2 cols × 4 rows, spacing `100 mm`, `yi = ±7.5, ±15 cm`, M20 10.9-grade):**
- Strengths (Appendix 1.4): `fvb = 310 N/mm²`, `fcb = 615 N/mm²`, `ftb = 500 N/mm²`, `de = 17.65 mm`, `Σt = 18 mm`.
- `Nt = (50 × 15) / (2 × (2 × 7.5² + 2 × 15²)) × 100 = 66.7 kN`; `Nv = 300 / 8 = 37.5 kN`.
- Capacities: `Nvb = 1 × (π × 17.65² / 4) × 310 × 10^-3 = 75.8 kN`; `Ncb = 20 × 18 × 615 × 10^-3 = 221.4 kN`; `Ntb = (π × 17.65² / 4) × 500 × 10^-3 = 122.3 kN`.
- Check: `√((37.5/75.8)² + (66.7/122.3)²) = 0.74 < 1.0`, and `Nv = 37.5 kN < Ncb / 1.2 = 184.5 kN` → **OK**.
- **Conclusion:** Bearing-type requires fewer bolts (8 vs. 10) than friction-type.

---

## Example 6-1: Tension Member Selection (Double Angle Steel)
**Given:** Q235BF (`f = 215 N/mm²`, `fu = 370 N/mm²`), `N = 620 kN`, `l0x = 600 cm`, `l0y = 1200 cm`, allowable `[λ] = 350`, no cross-section weakening (`An = A`).
- Required area: `A ≥ 620 × 10^3 / 215 × 10^-2 = 28.84 cm²` (also `An ≥ N / (0.7 fu) = 23.94 cm²`).
- Required radii of gyration: `ix ≥ 600 / 350 = 1.71 cm`, `iy ≥ 1200 / 350 = 3.43 cm`.
- **Choice A (Unequal double angle `2∠100×63×10`):** `A = 30.934 cm²`, `ix = 1.74 cm`, `iy = 5.09 cm` (lightest, `λx = 345` close to `350`).
- **Choice B (Equal double angle `2∠110×7`):** `A = 30.392 cm²`, `ix = 3.41 cm`, `iy = 4.93 cm` (`λx = 176`, `λy = 243` — smaller area AND more balanced stiffness!). **Preferred: `2∠110×7`.**

---

## Example 6-3: Axial Compression Column Global Stability Check (Welded I-Section)
**Given:** Q235 (`f = 215 N/mm²`), flanges `300 × 12 mm`, web `200 × 6 mm`, `l0x = 5000 mm`, `l0y = 2500 mm`.
1. **Properties:**
   - `A = 300 × 12 × 2 + 200 × 6 = 8400 mm²`
   - `Ix = (1/12) × 6 × 200³ + 2 × ((1/12) × 300 × 12³ + 300 × 12 × 106²) = 8.5 × 10^7 mm^4`
   - `Iy = (1/12) × 200 × 6³ + 2 × ((1/12) × 12 × 300³) = 5.4 × 10^7 mm^4`
   - `ix = √(Ix / A) = 100.63 mm`, `iy = √(Iy / A) = 80.2 mm`
2. **Stability (Class b):**
   - x-axis: `λx = 5000 / 100.6 = 49.7 < 150` → `φx = 0.8575` → `Nx = 0.8575 × 8400 × 215 = 1.55 × 10^6 N = 1550 kN`
   - y-axis: `λy = 2500 / 80.2 = 31.17 < 150` → `φy = 0.9315` → `Ny = 0.9315 × 8400 × 215 = 1.68 × 10^6 N = 1680 kN`
3. **Critical axial load:** `N = min(Nx, Ny) = 1.55 × 10^6 N = 1550 kN`.

---

## Example 6-7: Double-Angle T-Section Compression Member (Equilateral vs. Inequilateral, Flexural-Torsional Buckling)
**Given:** `N = 780 kN`, Q235 (`f = 215 N/mm²`), `l0x = 150 cm`, `l0y = 300 cm` (`l0y = 2 l0x`), Class b.
- **Equilateral (`2∠125×10`):** `A = 48.75 cm²`, `ix = 3.85 cm`, `iy = 5.59 cm` (controlled by bending-torsional buckling `λyz ≈ 1.15 λy`).
- **Inequilateral (`2∠140×90×10`, long legs out):** `A = 44.522 cm²`, `ix = 2.56 cm`, `iy = 6.84 cm`.
  - `λx = 150 / 2.56 = 58.6`, `λy = 300 / 6.84 = 43.9`
  - `λz = 3.7 (b1 / t) = 3.7 × (140 / 10) = 51.8 > λy = 43.9`
  - `λyz = λz [1 + 0.06 (λy / λz)²] = 51.8 × [1 + 0.06 × (43.9 / 51.8)²] = 54.0 < λx = 58.6`
  - Governed by `λx = 58.6` → `φ = 0.815` → `N / (φ A f) = 780 × 10^3 / (0.815 × 44.522 × 10^2 × 215) = 0.9998 < 1.0` → **OK**.
- **Conclusion:** When `l0y > 2 l0x`, inequilateral double-angle T-section (`A = 44.52 cm²`) is more economical than equilateral (`48.75 cm²`).

---

## Example 6-8: Battened Lattice Column Stability Check
**Given:** `N = 1550 kN`, `2[28b]` (`A1 = 45.63 cm²`, `ix = 10.6 cm`, `iy = 12.20 cm`, `i1 = 2.30 cm`), `l0x = l0y = 600 cm`, Q235 (`f = 215 N/mm²`).
- `λx = 600 / 10.6 = 56.6`, `λy = 600 / 12.20 = 49.2`.
- **When batten clear spacing `a = 80 cm`:** `λ1 = 80 / 2.30 = 34.8 < 40`; `λ0y = √(49.2² + 34.8²) = 60.3` → `φ = 0.806`; `N/(φAf) = 0.980 < 1.0`, **HOWEVER** `λ1 = 34.8 > 0.5 × 60.3 = 30.2` → **Does NOT meet GB 50017!**
- **When `a = 65 cm`:** `λ1 = 65 / 2.30 = 28.3 ≤ 0.5 × 56.8 = 28.4` and `≤ 40`; `λ0y = √(49.2² + 28.3²) = 56.8` → `φ = 0.824`; `N/(φAf) = 0.959 < 1.0` → **OK!**

---

## Example 6-9: Design of Battened Double-Channel Lattice Column
**Given:** `NGk = 370 kN`, `NQk = 746 kN`, `l0x = l0y = 600 cm`, Q235 (`f = 215 N/mm²`).
1. Design load: `N = 1.3 × 370 + 1.5 × 746 = 1600 kN`.
2. Assume `λx = 56` (Class b → `φ = 0.828`): `A1 ≥ 1600×10^3 / (2 × 0.828 × 215) × 10^-2 = 44.94 cm²`, `ix ≥ 600/56 = 10.7 cm` → select **`2[28b]`** (`A1 = 45.63 cm²`, `ix = 10.6 cm`, `i1 = 2.30 cm`, `x0 = 2.02 cm`).
3. Equal stability principle (`λ0y = λx = 56.6`):
   - Limb slenderness limit: `λ1 < 40` and `λ1 < 0.5 λx = 28.3` → `a ≤ 28.3 × 2.30 = 65.1 cm` → choose **`a = 65 cm`** (`λ1 = 28.3`).
   - Required `λy = √(56.6² - 28.3²) = 49.0` → `iy = 600 / 49.0 = 12.24 cm`.
   - From `iy = √(i1² + (b/2 - x0)²)` solve channel back-to-back distance `b`.

---

## Example 6-10: Design of Laced Double-Channel Lattice Column
**Given:** Same `2[28b]` (`A1 = 45.63 cm²`, `i1 = 2.30 cm`, `x0 = 2.02 cm`, `λx = 56.6`), lacing bar `1∠45×4` (`A1x = 2 × 3.49 = 6.98 cm²`), `N = 1600 kN`.
1. Equal stability: `λ0y = √(λy² + 27 A / A1x) = 56.6` → `λy = √(56.6² - 27 × 2 × 45.63 / 6.98) = 53.4` → `iy = 600 / 53.4 = 11.24 cm` → `b = 26.04 cm` → adopt **`b = 26 cm`**.
2. Check with `b = 26 cm`, lacing node spacing `a = 250 mm` (`α ≈ 45°`):
   - `iy = √(2.30² + (26/2 - 2.02)²) = 11.22 cm`, `λy = 600 / 11.22 = 53.5`.
   - `λ0y = √(53.5² + 27 × 2 × 45.63 / 6.98) = 56.7 > λx = 56.6`.
   - Single limb: `λ1 = 25 / 2.30 = 10.9 < 0.7 × 56.7 = 39.7` → **OK**.
   - Global stability: `λ0y = 56.7` → `φ = 0.8245` → `N / (φ A f) = 1600×10^3 / (0.8245 × 2 × 45.63 × 10^2 × 215) = 0.989 < 1.0` → **OK**.

---

## Example 7-1: Secondary Beam (I45a) Strength, Local Bearing & Deflection Check
**Given:** Hot-rolled I45a (`Ix = 32200×10^4 mm^4`, `Wx = 1430×10^3 mm³`, `Sx = 834×10^3 mm³`, `h = 450 mm`, `b = 150 mm`, `t = 18.0 mm`, `tw = 11.5 mm`, `r = 13.5 mm`, self-weight `0.788 kN/m`), span `l = 6 m`, spacing `3.0 m`, dead `3.5 kN/m²`, live `9.5 kN/m²`, Q235 (`t = 18 > 16 mm` → `f = 205 N/mm²`, `fv = 120 N/mm²`, Class S1 → `γx = 1.05`).
- Loads: `qk = 39.788 kN/m`, `q = 57.42 kN/m`, `Mmax = q l² / 8 = 258.39 kN·m`, `Vmax = q l / 2 = 172.26 kN`.
- **Bending:** `σmax = (258.39 × 10^6) / (1.05 × 1430 × 10^3) = 172.09 N/mm² < 205` → **OK**.
- **Shear:** `τmax = (172.26×10^3 × 834×10^3) / (32200×10^4 × 11.5) = 38.58 N/mm² < 120` → **OK**.
- **Local compressive stress at support (`a = 80 mm`, no stiffener):**
  `hy = t + r = 18 + 13.5 = 31.5 mm`; `lz = a + 2.5 hy = 80 + 2.5 × 31.5 = 158.75 mm`
  `σc = (1.0 × 172.26 × 10^3) / (158.75 × 11.5) = 94.36 N/mm² ≤ 205` → **OK**.
- **Deflection:**
  Total `vT / l = (5 / 384) × (39.788 × 6000³) / (2.06×10^5 × 32200×10^4) = 1/593 < 1/250` → **OK**.
  Live `vQ / l = 1/828 < 1/300` → **OK**.

---

## Example 7-2: Uniaxial Symmetrical Welded I-Beam Global Stability (Q355)
**Given:** Q355 (`f = 305 N/mm²`, `εk = √(235/355) = 0.814`), span `l1 = 6 m`, top flange `390 × 16 mm`, web `1000 × 10 mm`, bottom flange `200 × 14 mm`, `q = 1.3×75 + 1.5×170 = 352.5 kN/m`, `Mx = 1586.3 kN·m`.
- Section class: Flange `b'/t = 11.9` (`13 εk < 11.9 < 15 εk`? `13×0.814=10.6`, `15×0.814=12.2` → Class S4); Web `h0/tw = 100` (`75.7 < 100 < 100.9` → Class S4). Thus **`γx = 1.0`**.
- Properties: `A = 190.4 cm²`, `y1 = 42.4 cm`, `y2 = 60.6 cm`, `Ix = 300248 cm^4`, `I1 = 7909 cm^4`, `I2 = 933 cm^4`, `Iy = 8842 cm^4`, `iy = 6.81 cm`, `λy = 600/6.81 = 88.1`, `W1x = 7081 cm³`, `W2x = 4955 cm³`, `h = 103 cm`.
- Global stability:
  - `αb = I1 / (I1 + I2) = 7909 / 8842 = 0.894 > 0.8`
  - `ξ = (l1 t1) / (b1 h) = (600 × 1.6) / (39 × 103) = 0.239 < 1.0`
  - `βb = 0.95 (0.69 + 0.13 ξ) = 0.685`
  - `ηb = 0.8 (2 αb - 1) = 0.8 (2 × 0.894 - 1) = 0.630`
  - `φb = βb × (4320 / λy²) × (A h / W1x) × [√(1 + (λy t1 / (4.4 h))²) + ηb] × εk² = 1.173 > 0.6`
  - Elastic-plastic correction: `φ'b = 1.07 - 0.282 / φb = 1.07 - 0.282 / 1.173 = 0.8296`.
- Checks:
  - Tension flange bending stress: `Mx / (γx W2x) = 1586.3×10^6 / (1.0 × 4955×10^3) = 320.1 N/mm² > 305` (exceeds by ~5% → **NOT OK**).
  - Global stability: `Mx / (φ'b W1x f) = 1586.3×10^6 / (0.8296 × 7081×10^3 × 305) = 0.885 < 1.0` → **OK**.

---

## Example 7-3: Biaxial vs. Uniaxial Symmetrical I-Beam (Reinforced Compression Flange)
**Given:** Q235 (`f = 215 N/mm²`, `εk = 1.0`), span `l = l1 = 12 m`, mid-span concentrated load `P = 1.46 Pk`, total area `A = 248 cm²`, height `h = 123.2 cm` (`γx = 1.0`, Class S4).
- **Biaxial (`2 × 400×16` flanges + `1200×10` web):** `Iy = 17067 cm^4`, `λy = 144.6`, `βb = 0.800`, `φb = 0.548 < 0.6` → `Mx = 1180.4 kN·m`, `P = 393.5 kN`, `Pk = 269.5 kN`.
- **Uniaxial (`480×16` top flange, `320×16` bottom flange, `1200×10` web — SAME area!):** `αb = 0.771`, `ηb = 0.434`, `φb = 0.768 > 0.6` → `φ'b = 0.703` → `Mx = 1660 kN·m` (tension flange check `1924 > 1660` OK), `P = 553.3 kN`, `Pk = 379.0 kN`.
- **Conclusion:** Reinforcing the compression flange increases load capacity by **+40.6%** with the exact same steel weight!

---

## Example 7-4: Steel Platform Secondary Beam (I36b) & Main Beam (HM600×300×12×20) Design
- **Secondary beam (`l = 6 m`, spacing `3 m`, Q235 `f = 215 N/mm²`, `γx = 1.05`, lateral stability ensured by welded RC deck):**
  - `qk = 31.5 kN/m`, `q = 45.2 kN/m`, `Msk = 141.8 kN·m`, `Mx = 203.4 kN·m`.
  - Required `Wx ≥ 919.0 cm³`, `Ix ≥ 10971 cm^4` → select **`I36b`** (`Wx = 919 cm³`, `Ix = 16500 cm^4`, `g = 0.644 kN/m`).
  - Including self-weight: `Mx = 207.2 kN·m` → `σ = 214.7 < 215` OK; `τ = 38.0 << 125` OK.
- **Main beam (`l = 9 m`, point loads at third-points `l/3 = 3 m`, `[v/l] = 1/400`):**
  - Reaction from secondary beams: `Pk = 193 kN`, `P = 276 kN`; `Msk = 579 kN·m`, `M = 828 kN·m`.
  - Select **`HM600×300×12×20`** (`Wx = 3890 cm³`, `Ix = 114000 cm^4`, `t = 20 > 16 mm` → `f = 205 N/mm²`, `tw = 12 < 16 mm` → `fv = 125 N/mm²`).
  - Including self-weight (`gk = 1.44 kN/m`): `Mx = 847.0 kN·m`, `V = 284.4 kN`.
  - Bending: `σ = 207.4 ≈ 205` (OK within tolerance); `l1 / b1 = 3000 / 300 = 10 < 16` → no LTB check needed!
  - Shear: `τ = 40.3 << 125` OK; Deflection: `vT / L = 1/440 < 1/400` OK.

---

## Example 8-2: Beam-Column In-Plane Stability Check (Chapter 8)
**Given:** `N = 900 kN`, `M1 = 900 × 0.15 = 135 kN·m`, `M2 = 900 × 0.1 = 90 kN·m` (same direction, no transverse load), `l0x = 800 cm`, Q235 (`f = 215 N/mm²`), `γx = 1.05`.
- Section properties: `A = 141.8 cm²`, `Ix = 107037 cm^4`, `W1x = 3176.17 cm³`, `ix = 27.47 cm`.
- Slenderness: `λx = 800 / 27.47 = 29.12` → `φx = 0.9386`.
- Equivalent moment factor: `βmx = 0.6 + 0.4 (M2 / M1) = 0.6 + 0.4 × (90 / 135) = 0.867`.
- Euler critical parameter: `N'Ex = (π² E A) / (1.1 λx²) = (π² × 206000 × 141.8 × 10^2) / (1.1 × 29.12²) = 30876.46 kN`.
- **In-plane stability check:**
  `N / (φx A) + (βmx Mx) / (γx W1x (1 - 0.8 N / N'Ex))`
  `= (900 × 10^3) / (0.9386 × 141.8 × 10^2) + (0.867 × 135 × 10^6) / (1.05 × 3176.17 × 10^3 × (1 - 0.8 × 900 / 30876.45))`
  `= 103.6 N/mm² ≤ f = 215 N/mm²` → **OK!**

---

## Example 8-3: Beam-Column Out-of-Plane Global Stability Check (Chapter 8)
**Given:** Welded H-section: flanges `300 × 15 mm`, web `750 × 12 mm`, `N = 1000 kN`, `Mx = 400 kN·m`, `l0y = 4000 mm`, Q235 (`f = 215 N/mm²`), `βtx = 0.65`, H-section `η = 1.0`.
1. **Properties:**
   - `A = 2 × 300 × 15 + 750 × 12 = 18000 mm²`
   - `Iy = 2 × (15 × 300³ / 12) = 6.75 × 10^7 mm^4` → `iy = √(Iy / A) = 61 mm`
   - `Ix = 2 × 300 × 15 × 382.5² + (12 × 750³ / 12) = 1.739 × 10^9 mm^4` → `ix = 311 mm`
   - `W1x = Ix / 390 = 4458029 mm³`
   - `λy = 4000 / 61 = 65.57`
2. **Out-of-plane stability:**
   - Class b → `φy = 0.777`.
   - Beam stability factor (approximate for beam-columns): `φb = 1.07 - (λy² / 44000) × (fy / 235) = 1.07 - (65.57² / 44000) × 1 = 0.972`.
   - **Check:**
     `N / (φy A) + η × (βtx Mx) / (φb W1x)`
     `= (1000 × 10^3) / (0.777 × 18000) + 1.0 × (0.65 × 400 × 10^6) / (0.972 × 4458029)`
     `= 71.5 + 60.0 = 131.5 N/mm² < 215 N/mm²` → **OK!**
