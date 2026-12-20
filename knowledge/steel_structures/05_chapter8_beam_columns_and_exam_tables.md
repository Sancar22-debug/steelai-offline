# Chapter 8 (Beam-Columns), Column Bases, Trusses & Complete GB 50017-2017 Exam Tables

**Source Alignment:** *Basic Principles of Steel Structures Design* (Zhao Bida, Ruan Weidong, Cheng Xin — Metallurgical Industry Press) & **GB 50017-2017** (*Standard for Design of Steel Structures*).

---

## Chapter 8: Beam-Columns (Members under Combined Axial Force & Bending) — Thinking Questions & Theory

### 8.1 Difference Between Axially Compressed Columns and Beam-Columns
- **Axially compressed column:** Carries axial force `N` only; fails by bifurcation buckling (`N / (φ A f) ≤ 1.0`).
- **Beam-column (eccentrically compressed member):** Carries axial force `N` and bending moment `M = N·e` (or transverse loads) simultaneously. Lateral deflection begins immediately upon loading, creating second-order `P-δ` moments (`M_total = M + N·δ`). Therefore, its in-plane instability is **limit-point (extreme-point) instability**, not ideal bifurcation buckling.

### 8.2 What Four Checks Are Required for a Solid-Web Beam-Column?
1. **Cross-section strength check** (at maximum moment / weakened net section):
   `N / An ± Mx / (γx Wnx) ± My / (γy Wny) ≤ f`
   *(For eccentric tension members, check both tension and compression fibers; when plastic development is restricted, e.g. Class S4 or fatigue, set `γx = γy = 1.0`.)*
2. **In-plane global stability check** (buckling in the plane of bending, e.g., about x-axis):
   `N / (φx A f) + (βmx Mx) / (γx W1x (1 - 0.8 N / N'Ex) f) ≤ 1.0`
   - Euler parameter: **`N'Ex = (π² E A) / (1.1 λx²)`**
   - `W1x` = elastic section modulus of the **more compressed fiber** (`Ix / y1`).
   - If the section is monosymmetric (e.g., T-section) and tension-side yielding can govern, also check the tension fiber:
     `|N / (A f) - (βmx Mx) / (γx W2x (1 - 1.25 N / N'Ex) f)| ≤ 1.0` (where applicable per code).
3. **Out-of-plane global stability check** (flexural-torsional buckling out of the bending plane):
   `N / (φy A f) + η × (βtx Mx) / (φb W1x f) ≤ 1.0`
   - Section factor **`η`**: `η = 1.0` for H-shaped / I-shaped / T-shaped open sections; `η = 0.7` for closed box sections.
   - Approximate beam stability factor for H/I beam-columns:
     `φb = 1.07 - (λy² / 44000) × (fy / 235)` (if `φb > 1.0`, take `φb = 1.0`).
4. **Local stability (flange & web width-to-thickness limits) & stiffness (`λ ≤ [λ]`):**
   - Ensure flange outstand `b'/t` and web `h0/tw` satisfy GB 50017 Class S1–S4 limits (scaled by `εk = √(235 / fy)`).
   - For webs under combined `N + M`, stress gradient parameter `α0 = (σmax - σmin) / σmax`: pure compression has `α0 = 0` (strictest web limit); pure bending has `α0 = 2.0` (largest allowable `h0/tw`).

### 8.3 Equivalent Bending Moment Factors `βmx` (In-Plane) & `βtx` (Out-of-Plane) — GB 50017-2017 Cl. 8.2.1
| Frame / Support Condition | Loading Condition | Formula for `βmx` / `βtx` |
| :--- | :--- | :--- |
| **Non-sway frame / braced member** | End moments `M1, M2` only (`|M1| ≥ |M2|`, no transverse load) | **`0.6 + 0.4 (M2 / M1)`** (`+` single curvature, `-` double curvature; generally `≥ 0.4`) |
| **Non-sway frame / braced member** | Transverse uniform or concentrated load (no end moments) | `βmx = 1.0` (uniform) or `1 - 0.2 N / N'Ex` (mid-span point load) |
| **Non-sway frame / braced member** | End moments + transverse load | `βmx = 1.0` (when moment diagrams add) or `0.85` (when opposing) |
| **Sway frame column / Cantilever** | Any general frame sway loading | **`βmx = 1.0`**, **`βtx = 1.0`** (conservative code rule) |
| **Out-of-plane `βtx` (braced segment)** | No transverse load between lateral braces | **`0.65 + 0.35 (M2 / M1)`** (textbook Example 8-3 uses `βtx = 0.65` when `M2 = 0`!) |

### 8.4 Biaxial Bending Beam-Column Stability Check (Combined `N`, `Mx`, `My`)
For doubly symmetric H/I or box sections bent about both principal axes:
1. Check about x-axis: `N / (φx A f) + (βmx Mx) / (γx W1x (1 - 0.8 N / N'Ex) f) + η × (βty My) / (φby W1y f) ≤ 1.0`
2. Check about y-axis: `N / (φy A f) + η × (βtx Mx) / (φbx W1x f) + (βmy My) / (γy W1y (1 - 0.8 N / N'Ey) f) ≤ 1.0`

### 8.5 Lattice (Built-Up) Beam-Columns (Bending About Virtual Axis)
- **In-plane stability (bending about virtual x-axis):** Use equivalent slenderness `λ0x` to find `φx` and `N'Ex = π² E A / (1.1 λ0x²)`, and set **`γx = 1.0`** (no plastic development across open lattice web!):
  `N / (φx A f) + (βmx Mx) / (W1x (1 - 0.8 N / N'Ex) f) ≤ 1.0`
- **Out-of-plane stability:** Usually checked by verifying each individual chord (limb) as an axially compressed member carrying `N1 = N/2 + Mx / a_chords` (for symmetric double-limb columns).

---

## Complete GB 50017-2017 Exam Lookup Tables

### Table A: Cross-Section Classification (S1–S4) & Plastic Development Coefficients (`γx`, `γy`)
Steel grade correction factor: **`εk = √(235 / fy)`** (`Q235 → 1.000`, `Q355 → 0.814`, `Q390 → 0.776`, `Q420 → 0.748`).

| Element (H/I Beam in Bending) | Class S1 | Class S2 | Class S3 | Class S4 |
| :--- | :---: | :---: | :---: | :---: |
| **Compression flange outstand `b' / t`** | `≤ 9 εk` | `≤ 11 εk` | `≤ 13 εk` | `≤ 15 εk` |
| **Web in pure bending `h0 / tw`** | `≤ 65 εk` | `≤ 72 εk` | `≤ 93 εk` | `≤ 124 εk` |

**Plastic Development Coefficients (`γx`, `γy`):**
- **Class S1, S2, S3 (static loads):**
  - Rolled / welded I-section & H-section: **`γx = 1.05`**, **`γy = 1.20`**
  - Closed Box section: **`γx = 1.05`**, **`γy = 1.05`**
  - Channel section: **`γx = 1.05`**, **`γy = 1.20`**
  - T-section: **`γx = 1.05`** (flange compressed) or **`1.20`** (web tip compressed)
- **Class S4 or Class S5, OR any beam requiring fatigue verification:** **`γx = 1.0`**, **`γy = 1.0`**!

### Table B: Column Effective Length Factor `μ` (`l0 = μ l`)
| End Boundary Condition | Theoretical `μ` | Practical Design `μ` |
| :--- | :---: | :---: |
| Both ends pinned (hinged–hinged) | `1.0` | **`1.0`** |
| One end fixed, one end pinned | `0.7` | **`0.7` – `0.8`** |
| Both ends fixed (clamped–clamped) | `0.5` | **`0.5` – `0.65`** |
| One end fixed, one end free (cantilever) | `2.0` | **`2.0`** |
| Sway frame column (unbraced) | `> 1.0` | Usually `1.2` – `2.0+` (depends on beam/column stiffness ratios `K1, K2`) |
| Non-sway frame column (braced) | `0.5` – `1.0` | Usually `0.5` – `1.0` |

### Table C: Allowable Slenderness Ratios `[λ]` (GB 50017-2017)
| Member Type | Allowable `[λ]` |
| :--- | :---: |
| Main columns, truss chords, load-bearing compression members | **`150`** |
| Secondary struts, bracing compression members | **`200`** |
| Tension members (general static load / truss chords) | **`350` – `400`** |
| Tension members (subject to direct dynamic / crane loads) | **`250` – `350`** (Example 6-1 uses `[λ] = 350`) |

### Table D: Standard Bolt Dimensions & Effective Tensile Area `Ae`
| Bolt Size | Nominal `d` (mm) | Standard Hole `d0` (mm) | Effective Dia `de` (mm) | Effective Area `Ae` (mm²) |
| :--- | :---: | :---: | :---: | :---: |
| **M16** | 16 | 17.5 (or 18) | 14.12 | 157 |
| **M20** | 20 | 21.5 (or 22) | 17.65 | 244.8 |
| **M22** | 22 | 24 | 19.65 | 303.4 |
| **M24** | 24 | 26 | 21.19 | 352.5 |
| **M27** | 27 | 30 | 24.19 | 459.4 |
| **M30** | 30 | 33 | 26.72 | 560.6 |

### Table E: Column Base Design & Roof Truss Quick Reference
- **Pinned (Hinged) Column Base:** Transfers axial force `N` and shear `V` (no moment). Components: base plate (slab), anchor bolts (2 or 4, nominal M20–M24 for erection/shear), optional stiffener ribs / shoe plates.
  - Required base plate area: `A_plate = B × L ≥ N / fc` (where `fc` is concrete foundation bearing strength).
  - Base plate thickness `t` is determined from bending of cantilevered/supported plate segments under uniform bearing pressure `q = N / (B L)`: `t ≥ √(6 Mmax / f)`.
- **Fixed (Rigid) Column Base:** Transfers `N`, `V`, AND bending moment `M`. Uses heavy anchor bolts outside the column flange to resist uplift tension, thick base plate + tall boot/stiffener plates.
- **Steel Roof Truss Design:**
  - Chords carry primary axial forces from global moment; web diagonals/verticals carry shear.
  - Double-angle T-sections (`2∠`) connected to gusset plates are classic; keep `l0y = 2 l0x` matched by unequal double angles with long legs back-to-back or out (as in Example 6-7!).
  - Gusset plate thickness is selected by maximum web member force; keep `10–20 mm` clearance between chord and web member ends to avoid weld crowding and stress concentration.

---

## Textbook-Style Step-by-Step Solution Templates (Match Exam Marking Scheme!)

When solving any calculation problem from *Basic Principles of Steel Structures Design*, follow this exact sequence:
1. **Given & Code Constants (GB 50017):** Steel grade (`Q235` / `Q355`), thickness `t` → lookup `f`, `fv`, `εk = √(235/fy)`, weld `ffw` or bolt `fvb/fcb/ftb/P/μ`.
2. **Design Loads (ULS vs. SLS):** Apply `γG = 1.3`, `γQ = 1.5` for strength/stability (ULS); use unfactored characteristic loads `qk`, `Pk` for deflection (SLS).
3. **Section Properties:** Compute `A`, `An`, `Ix`, `Iy`, `Wx`, `Wy`, `Sx`, `ix = √(Ix/A)`, `iy = √(Iy/A)`, `λx = l0x/ix`, `λy = l0y/iy`.
4. **Formula & Substitution:** State the exact GB 50017 equation first, plug in values with consistent units (`N` and `mm` → `N/mm²` = MPa!), and evaluate.
5. **Conclusion:** Explicitly write `≤ f → OK` (satisfies requirements) or `> f → NOT OK` (fails; state how to fix, e.g., increase plate thickness, add lateral bracing, upgrade bolt grade).
