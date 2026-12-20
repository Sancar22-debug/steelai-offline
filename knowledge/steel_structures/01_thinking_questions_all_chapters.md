# Basic Principles of Steel Structures Design — Thinking Questions & Exam Reference (All Chapters)

Source: Course reference sheets aligned with *Basic Principles of Steel Structures Design* (Zhao Bida, Ruan Weidong, Cheng Xin, Metallurgical Industry Press) and **GB 50017-2017**.

---

## Chapter 1: Introduction to Steel Structures

### 1.1 Advantages and Disadvantages of Steel Structures
**Advantages:**
- **High strength & light weight:** High strength-to-weight ratio results in smaller member sections, reduced dead load, and lower foundation costs.
- **Uniform material & reliability:** Homogeneous, isotropic steel closely matches elastic-plastic analysis assumptions.
- **Good plasticity & toughness:** High ductility absorbs energy and provides warning before brittle failure (ideal for seismic and dynamic loads).
- **High industrialization & fast erection:** Shop-fabricated components enable rapid, all-weather on-site assembly.
- **Good sealing performance:** Welded structures are airtight and watertight (suitable for tanks and pressure vessels).
- **Sustainability:** Easy to reinforce, modify, dismantle, and recycle.

**Disadvantages:**
- **Poor corrosion resistance:** Prone to rusting in humid or aggressive environments; requires regular protective painting or galvanizing and maintenance.
- **Poor fire resistance:** Strength and stiffness drop sharply at high temperatures (loses most capacity above 600 °C); requires fireproof coatings or cladding.
- **Buckling / stability sensitivity:** Slender members and thin plates are susceptible to overall and local buckling under compression or bending.
- **Fatigue & brittle fracture risk:** Prone to brittle fracture or fatigue failure under repeated cyclic loads or low temperatures.
- **Higher initial material cost:** Often requires higher upfront expenditure compared to reinforced concrete.

### 1.2 Four Basic Structural Members of Steel Structures
1. **Axial tension members (Tension ties):** Subjected primarily to axial tensile force (truss tension chords, hanger rods, bracing cables). Governed by net cross-section strength and slenderness limits.
2. **Axial compression members (Columns / Struts):** Subjected primarily to axial compressive force (truss compression chords, columns). Governed by overall stability (`φ`), strength, and local buckling.
3. **Flexural members (Beams / Girders):** Subjected primarily to bending moment and shear force (floor beams, plate girders, purlins). Checks bending strength, shear strength, local compressive stress, global lateral-torsional stability (`φb`), and deflection.
4. **Combined axial force and bending members (Beam-columns):** Subjected simultaneously to axial force (compression or tension) and bending moment (frame columns, crane columns, truss chords with transverse loads).

### 1.3 Chinese Steel Structure Design Codes & Specifications (GB, JGJ, CECS, DB)
| Code | Category / Authority | Meaning / Representation | Example |
| :--- | :--- | :--- | :--- |
| **GB** | National Standard (Mandatory; GB/T recommended) | Guobiao (国家标准) — nationwide fundamental design standards | **GB 50017** (Standard for Design of Steel Structures) |
| **JGJ** | Industry / Sector Standard | Jianzhu Gongye (行业标准) — issued by MOHURD for building sectors | **JGJ 99** (Steel Structure of Tall Buildings) |
| **CECS** | Association / Society Standard | China Association for Engineering Construction Standardization (协会标准) | **CECS 102** (Light-weight Steel Gabled Frames) |
| **DB** | Local / Provincial Standard | Difang Biaozhun (地方标准) — regional climate/seismic rules | **DB11 / DB31** (Beijing / Shanghai standards) |

### 1.4 Common Structural Forms of Steel Structures
- **Portal / Gabled Frames:** Single-story rigid frames for industrial workshops, warehouses, logistics centers.
- **Multi-story & High-rise Steel Frames:** Pure frames, frame-braced, frame-shear wall, or tube structures.
- **Truss Structures:** Planar or spatial triangulated frameworks carrying loads primarily by axial forces (roofs, bridges).
- **Space Structures (Space Frames & Latticed Shells):** 3D triangulated grids or curved shells for stadiums, airports, exhibition halls.
- **Suspension & Cable-Stayed Structures:** High-strength cables for long-span bridges and lightweight roofs.
- **Arch Structures:** Curved systems transferring loads mainly via axial compression to abutments.
- **Towers & Masts:** Tall, slender latticed or tubular structures for transmission lines, telecom, wind turbines.
- **Plate & Shell Structures:** Thin welded steel plates for storage tanks, silos, pressure vessels, offshore platforms.

---

## Chapter 2: Structural Steel Materials & Properties

### 2.1 Material Requirements for Steel Structures
- **High strength:** High yield strength (`fy`) and tensile strength (`fu`) for lighter, smaller sections.
- **Good plasticity and toughness:** Ability to stretch and absorb energy under impact or earthquakes without snapping suddenly.
- **Good weldability:** Easy to weld without cracking or becoming brittle (requires low carbon content).
- **Good cold-forming ability:** Can be bent or shaped at room temperature without cracking.
- **Durability and uniformity:** Consistent internal quality with good resistance to aging and corrosion.

### 2.2 Main Mechanical Properties of Steel
- **Strength (`fy`, `fu`):** Maximum stress before yielding (permanent deformation) or fracture.
- **Plasticity (Ductility):** Measured by elongation (`δ`) and area reduction (`ψ`).
- **Cold-bending property:** Tests both plasticity and internal metallurgical quality by bending cold without cracking.
- **Impact toughness (`αk` / Akv):** Ability to absorb sudden shock or dynamic energy without brittle fracture (critical in cold weather).
- **Fatigue resistance:** Ability to survive repeated loading and unloading cycles without cracking.
- **Elastic modulus (`E`):** Stiffness; for structural steel, `E = 2.06 × 10^5 N/mm²` (MPa).

### 2.3 Main Chemical Components Influencing Steel Behavior
| Element | Role | Effect on Steel Behavior |
| :--- | :--- | :--- |
| **Carbon (C)** | Main element | Increases strength & hardness, but reduces plasticity, toughness, and weldability. Kept low (`≤ 0.22%`) for structural steel. |
| **Manganese (Mn)** | Beneficial | Increases strength & toughness, removes O/S impurities, improves cold-brittleness resistance. |
| **Silicon (Si)** | Beneficial | Deoxidizer; raises strength in small amounts, but excess lowers plasticity & weldability. |
| **Sulfur (S)** | Harmful | Causes **hot-brittleness** (cracking at high temperatures during rolling/welding) and lowers toughness. |
| **Phosphorus (P)** | Harmful | Slightly raises strength, but causes severe **cold-brittleness** (sudden cracking in cold weather) and hurts weldability. |
| **Oxygen (O) & Nitrogen (N)** | Harmful | Form brittle oxides/nitrides causing aging, lowering toughness and weldability. |

### 2.4 Effect of Temperature on Steel Properties
- **Normal temperature (`-20 °C` to `+200 °C`):** Stable, strong, ductile, predictable elastic-plastic behavior.
- **High temperature (`200–300 °C` — Blue-brittleness zone):** Strength rises slightly, but plasticity and toughness drop.
- **Above `300 °C`:** Both strength and elastic modulus (`E`) fall rapidly.
- **Around `600 °C`:** Steel loses almost all load-carrying capacity (requires fireproof coatings).
- **Low temperature (below `0 °C`):** Strength rises slightly, while plasticity and impact toughness drop sharply — prone to sudden **cold-brittleness** (brittle fracture).

---

## Chapter 3: Instability, Failure Modes, Fatigue & Brittle Fracture

### 3.1 Structural Instability & Categories
Structural instability (buckling) occurs when a member or structure under compression or bending suddenly loses its original equilibrium shape and undergoes large lateral or torsional deformation before material crushing.
- **By equilibrium / buckling type:** Bifurcation buckling (ideal elastic/inelastic), limit-point (snap-through) buckling, and snap-back buckling.
- **By scale / scope:** Global (overall) stability (flexural, torsional, or flexural-torsional buckling of columns; lateral-torsional buckling of beams) vs. local stability (plate buckling of flanges and webs).
- **By material state:** Elastic instability vs. elastoplastic (inelastic) instability.
- **By system interaction:** Member instability vs. structural system (frame/truss) instability.

### 3.2 Possible Failure Modes of Steel Structures
1. **Strength / Yielding Failure:** Stress exceeds yield (`fy`) or ultimate (`fu`), causing excessive plastic deformation or net-section rupture.
2. **Instability (Buckling):** Loss of global or local stability under compression/bending (`φx`, `φy`, `φb`, web/flange buckling).
3. **Brittle Fracture:** Sudden cleavage fracture with negligible plastic deformation (triggered by low temperature, defects, or stress concentration).
4. **Fatigue Failure:** Progressive crack initiation and propagation under repeated cyclic loading below static yield strength.
5. **Connection Failure:** Weld cracking, bolt shear/tension rupture, bearing failure, or block shear at joints.
6. **Serviceability / Environmental Failure:** Excessive deflection/vibration, corrosion section loss, or fire-induced thermal collapse.

### 3.3 Fatigue Damage Accumulation & Prevention Measures
**Factors affecting damage accumulation:**
- Stress history: Stress range (`Δσ`), mean stress, load amplitude, cycle count, variable-amplitude sequence.
- Geometry & details: Notch severity, stress concentration factors, weld profile, abrupt cross-section changes.
- Material & fabrication: Residual stresses, initial flaws/porosity, toughness, surface finish.
- Environment: Corrosion-fatigue synergy, sub-zero/elevated temperature, impact/vibration.

**Prevention measures:**
- Design & detailing: Smooth transitions, avoid sharp notches/re-entrant corners, favorable joint classes, limit stress ranges.
- Fabrication & QA: Controlled welding, preheat/PWHT, peening/grinding, NDT inspection.
- Protection & operation: Coatings/cathodic protection, periodic monitoring, retrofitting, load limits.

### 3.4 Direct Factors Affecting Brittle Fracture
1. **Low temperature:** Shifts steel across ductile-to-brittle transition (cold brittleness), sharply lowering impact toughness.
2. **Stress concentration & notches:** Sharp corners, cutouts, weld toes create triaxial tension restricting yielding.
3. **Internal defects & flaws:** Cracks, slag inclusions, lack of fusion, laminations, lamellar tearing act as fracture starters.
4. **High strain rate / impact loading:** Rapid shock loading raises yield stress faster than plastic flow can relieve peaks.
5. **Thickness & constraint:** Thicker plates increase through-thickness constraint (plane-strain state) and flaw probability.
6. **Poor toughness & residual stress:** High P/S/N, aging, and tensile welding residual stresses accelerate cleavage.

---

## Chapter 4: Basic Design Method of Steel Structures (GB 50017)

### 4.1 Allowable Stress Design (ASD) vs. Probability Limit State Design (LRFD / GB 50017)
| Aspect | Allowable Stress Design (ASD) | Probability Limit State Design (LRFD / GB 50017) |
| :--- | :--- | :--- |
| **Safety basis** | Single deterministic safety factor `K` on working stress: `σ ≤ [σ] = fy / K` | Semi-probabilistic reliability index `β` calibrated with partial factors (`γG`, `γQ`, `γR`) |
| **Uncertainty modeling** | Deterministic constants; does not separate load vs. resistance scatter | Separates variability of permanent loads, variable loads, resistance, and calculation models |
| **Load & response** | Checks unfactored service loads assuming linear-elastic behavior | Separates **ULS** (factored loads, partial plasticity, stability) from **SLS** (service/characteristic loads) |
| **Economy & consistency** | Reliability varies widely across dead/live ratios; often conservative/heavy | Uniform reliability across components and better economy |

Equations:
- ASD: `σ = N/A + M/W ≤ [σ]`
- Limit State (ULS): `γ0 S ≤ R(f, ak, ...)`

### 4.2 Meaning of Limit State, ULS vs. SLS, and Load Values
- **Limit State:** The boundary condition beyond which a structure or member ceases to fulfill its intended function (safety, occupancy, or durability).
- **Ultimate Limit State (ULS / Bearing Capacity Limit State):** Loss of safety or collapse — plastic yielding, fracture, global buckling (`φx`, `φy`, `φb`), local buckling, overturning, sliding, fatigue, brittle fracture. Uses **design (factored) loads** (`G = γG Gk`, `Q = γQ Qk`, with importance factor `γ0`).
- **Serviceability Limit State (SLS):** Impairment of normal use/comfort — excessive deflection, floor vibration, crane-rail misalignment. Uses **characteristic (standard) loads** (`γ = 1.0`, plus frequent/quasi-permanent combinations where applicable).

### 4.3 Structural Reliability and Degree of Reliability
- **Reliability (`Ps`):** Probability that a structure fulfills all specified functions during its design working life under stated environmental/loading conditions. With margin `Z = R - S`, `Ps = P(Z > 0)`.
- **Degree of reliability:** Quantified by survival probability `Ps` (failure probability `Pf = 1 - Ps`), or in design codes by the **reliability index `β = μZ / σZ`** (`Pf = Φ(-β)`). Higher target `β` is assigned to higher safety classes and brittle/sudden failure modes.

### 4.4 Steel Design Strength (`f`) vs. Standard Strength (`fk`)
- **Standard strength (`fk`):** Statistically controlled lower-bound strength (5th-percentile yield strength from mill tests, e.g., `fy = 235 MPa` for Q235).
- **Design strength (`f`):** Reduced strength for ULS equations after dividing by resistance factor (`f = fk / γR`). Example: Q235 with `t ≤ 16 mm` uses `f = 215 N/mm²` (tension/compression/bending) and `fv = 125 N/mm²` (shear).
- **Selection steps:** (a) Identify steel grade (Q235, Q355); (b) check governing plate thickness range (thicker plates have lower `f`); (c) match stress state (`f`, `fv`, `fce`, `ffw`); (d) look up GB 50017 table.

### 4.5 Partial Coefficients `γG`, `γQ`, and `γR`
- **`γG` (Permanent load partial factor):** Accounts for dead load variability. Taken as `1.3` (or `1.2` in earlier combinations) when unfavorable; `1.0` when favorable/stabilizing.
- **`γQ` (Variable load partial factor):** Accounts for live, wind, snow, crane load uncertainty. Taken as `1.5` (or `1.4` in legacy checks) when unfavorable; `0` when favorable.
- **`γR` (Resistance partial factor):** Accounts for material, geometry, residual stress, and model uncertainty; absorbed into tabulated `f` and stability factors (`φ`, `γx`).
- Combination check: `γ0 (γG Gk + γQ1 Q1k + Σ ψci γQi Qik) ≤ R(fk / γR, ...)`

---

## Chapter 5: Welded & Bolted Connections

### 5.1 I-Shaped Groove Welds under Combined N, V, and M
- Full-penetration Grade I or II groove welds match base metal tensile strength (`ftw = f`). Grade III tension welds require reduced `ftw`.
- **Flange groove welds:** Normal stress `σ = Nf / Awf ± M / Wwf ≤ ftw` (or `fcw`).
- **Web groove weld:** Shear stress `τ = V / (hw tw) ≤ fvw` (or `V S / (Iw t)`). Where bending/axial and shear coexist (e.g., flange-web junction): `σeq = √(σw² + 3τ²) ≤ 1.1 ftw`.

### 5.2 I-Shaped Fillet Welds under Combined N, V, and M
- Effective throat thickness `he = 0.7 hf`; calculated weld length `lw` deducts crater allowances (`2 hf` for continuous ends, or `1 hf` per open end).
- **Flange fillet welds:** Resist moment `M` and axial `N`: check `σf` against `βf ffw` (where `βf = 1.22` for static front/transverse loading, `1.0` for dynamic/side).
- **Web fillet welds:** Resist shear `τf = V / (2 he lw)` and web bending `σf`; combined check: `√((σf / βf)² + τf²) ≤ ffw`.

### 5.3 Fillet Weld Combined Stress (M, N, V, T) vs. Groove Welds
- Combined fillet throat check: `√((σf / βf)² + τf²) ≤ ffw`.
- Torsion + Shear (eccentric bracket): compute centroid `(x0, y0)`, `Ix`, `Iy`, polar inertia `J = Ix + Iy`, then at critical point:
  - `√(((σ_f^T + σ_f^V) / βf)² + (τ_f^T)²) ≤ ffw`.
- **Key differences from groove welds:** (a) Fillet welds use nominal throat stress with `βf` against `ffw`, whereas full-penetration groove welds use base-metal normal/shear criteria; (b) fillet groups explicitly use polar inertia `J = Ix + Iy` under torsion; (c) Grade I/II groove welds match parent metal strength when NDT-verified, whereas fillet welds are governed by electrode strength `ffw`.

### 5.4 Groove Welds vs. Fillet Welds under Diagonal Tension
- **Similarities:** Both resolve inclined force `F` into `Fx = F cosθ` and `Fy = F sinθ` and check ULS safety.
- **Differences:** Groove weld uses butt area `t · lw` with direct `σ`, `τ` against `ftw`, `fvw`; fillet weld uses effective throat area `2 he lw` with combined throat formula and `βf` against `ffw`.

### 5.5 Web Bolt Group Strength under V, N, and M
- Relative to bolt-group centroid: direct shear `Vi = V / n`, axial `Ni = N / n`, moment force `FMi = (M · ri) / Σ rk²` perpendicular to `ri`.
- Resultant on outermost/critical bolt: `Fi = √(Fix² + Fiy²)`.
- **Bearing-type bolts:** Check shear `Fi ≤ Nvb` and bearing `Fi ≤ Ncb`; if tension coexists: `√((Nv / Nvb)² + (Nt / Ntb)²) ≤ 1.0` and `Nv ≤ Ncb`.
- **Friction-type bolts:** Check slip resistance `Nv ≤ Nvb`; with combined shear + tension: `Nv / Nvb + Nt / Ntb ≤ 1.0` where `Ntb = 0.8 P`.

### 5.6 High-Strength Bolts: Pre-tension, Bearing & Friction vs. Bearing Type
- **Role of pre-tension (`P`):** Clamps plies tightly to generate high interfacial friction, prevents slip under service loads, reduces fatigue stress fluctuations in the bolt shank, and increases joint stiffness.
- **Pre-tension vs. bearing capacity:** `P` directly governs friction-type shear capacity (`Nvb = 0.9 k1 nf μ P` or `0.9 k n_f μ P`), NOT plate bearing capacity (`Ncb = d · Σt · fcb`), which depends on bolt diameter, plate thickness, and bearing strength.
- **Ordinary vs. High-strength bolts:** Ordinary bolts allow slip and rely on nominal shear/bearing/tension of the shank/threads. High-strength bolts use pre-tensioned clamping:
  - **Friction-type:** Load transferred by static friction across treated faying surfaces (no slip allowed); preferred for dynamic, cyclic, fatigue, and seismic joints.
  - **Bearing-type:** Slip allowed at ULS; shear and bearing on bolt shank/hole wall govern, giving higher capacity per bolt (fewer bolts needed) for static joints.

---

## Chapter 6: Axially Loaded Members

### 6.1 Equivalent Slenderness Ratio for Lattice Columns
Lattice (open-web) columns have lower shear stiffness between chords than solid columns, so extra shear deformation reduces buckling capacity. We replace `λx` (or `λy` about the virtual axis) with an **equivalent slenderness ratio**:
- **Laced column (lacing bars):** Triangulated lacing provides higher shear stiffness → smaller correction: `λ0x = √(λx² + 27 A / A1x)` (GB 50017; approximate `λ0x ≈ 1.1 λx`).
- **Battened column (batten plates):** Frame-like batten panels bend more under shear → larger correction: `λ0x = √(λx² + λ1²)`, where single-limb slenderness `λ1 = a / i1` must satisfy `λ1 ≤ 40` and `λ1 ≤ 0.5 λmax` (and for laced columns `λ1 ≤ 0.7 λmax` and `λ1 ≤ 40`).

### 6.2 Why Allowable Slenderness Ratio `[λ]` Is Specified
1. **Controls buckling sensitivity:** Very slender columns have low `φ` and high sensitivity to crookedness/eccentricity.
2. **Protects fabrication & erection:** Prevents permanent bending/damage during shop handling, transport, lifting, and bolting/welding.
3. **Ensures serviceability & stiffness:** Limits wind/seismic vibration and sagging in struts/bracing.
4. **Maintains structural role:** Keeps tension/reversal members from rattling or losing load path.

### 6.3 Forms of Global Instability of Columns
| Buckling Form | When It Occurs & Governing Stiffness |
| :--- | :--- |
| **Flexural buckling** | Most common (solid, welded H/I, box columns); governed by bending stiffness `EI` about weak axis or larger `λ = l0 / i`. |
| **Torsional buckling** | Members with very low torsional stiffness `GJ` (cruciform/star or thin open doubly symmetric shapes) under pure axial compression. |
| **Flexural-torsional buckling** | Monosymmetric or asymmetric open sections (channels, angles, T-sections) where shear center ≠ centroid, causing coupled bend + twist. |

### 6.4 Effects of Initial Defects on Bearing Capacity
- **Initial crookedness (bow `δ0`):** Creates secondary `P-δ` moments immediately, causing earlier edge yielding and lower peak load.
- **Initial load eccentricity:** Shifts `N` off centroid, turning pure compression into compression + bending.
- **Residual stress (rolling, flame-cutting, welding):** Causes early partial yielding in compressed zones, shrinking the elastic core (`Et < E`). Strongest impact in **medium-slenderness (elastoplastic)** columns; negligible in very slender elastic columns.

### 6.5 Main Factors Affecting Global Stability of Axial Compression Members [Exam Priority]
Governed by `N / (φ A f) ≤ 1.0`:
1. **Slenderness ratio (`λ = l0 / i`):** Strongest factor (`l0 = μ l`, `i = √(I / A)`). Higher `λ` drops `φ` sharply.
2. **Cross-section shape & axis:** Determines `Ix` vs. `Iy`, torsional rigidity, and flexural vs. coupled buckling.
3. **Residual stress distribution:** Welded vs. rolled, plate thickness, edge preparation shift the column curve (Class a, b, c, d).
4. **Initial imperfections:** Bow/sweep, out-of-plumbness, accidental eccentricity.
5. **Yield strength (`fy`) & modulus (`E`):** Higher `fy` helps short/medium columns, but slender elastic buckling depends on `E` (`λ̄ = (λ/π)√(fy/E)`).
6. **End restraints:** Pinned, fixed, or braced ends alter effective length factor `μ`.

### 6.6 Why `φ` Is Classified by Section & Axis
- Different cross-sections and axes have different residual stress magnitudes/patterns, weld heat inputs, and imperfection sensitivities. One curve would under-protect heavy welded sections or over-penalize rolled sections.
- **Are both principal axes always the same class?** **No.** In a welded H-section, buckling about x-axis (strong axis, flange-dominated) and y-axis (weak axis, compressive residual stress at flange tips/web junction) can belong to different classes depending on thickness and code rules.

### 6.7 Measures to Improve Global Stability Without Increasing Area `A`
1. **Redistribute material outward:** Increase section depth/width (with thinner plates within local limits) to raise `I` and `i = √(I / A)`.
2. **Balance `ix` and `iy`:** Proportion sections or use box/tubular shapes so weak axis does not govern.
3. **Add lateral bracing / intermediate supports:** Reduce unbraced length `l0` and `μ`, lowering `λ`.
4. **Use built-up / lattice columns:** Separate chords with lacing or battens to achieve huge `i` for the same `A`.
5. **Control fabrication & residual stresses:** Balanced welding sequences and proper end detailing.

### 6.8 Local Stability of Axial Members
- **Definition:** Ability of component plates (flanges, webs, box walls) to resist local buckling/wrinkling before the member reaches global capacity `φ A f`.
- **Prevention measures:** Keep `b1 / t` and `h0 / tw` within GB 50017 limits scaled by `εk = √(235 / fy)` (e.g., flange outstand `b1 / t ≤ 13 εk`), add longitudinal ribs/stiffeners/diaphragms, prefer closed box or stiffened-edge sections, or slightly thicken critical plates.

---

## Chapter 7: Flexural Members (Beams) & Plate Girders

### 7.1 Contents of Strength Calculation for a Steel Beam
1. **Bending (normal) stress:** `σ = Mx / (γx Wx) ≤ f` (biaxial: `Mx / (γx Wx) + My / (γy Wy) ≤ f`).
2. **Shear stress:** `τ = V S / (Ix tw) ≤ fv` (checked at neutral axis / max shear).
3. **Local compressive (bearing) stress:** `σc = ψ F / (tw lz) ≤ f` where concentrated loads/reactions act on the flange without bearing stiffeners (`lz = a + 5 hy` or `a + 2.5 hy` at support).
4. **Combined (equivalent) stress:** `σeq = √(σ² + 3τ²) ≤ 1.1 f` (or `√(σ² + σc² - σ σc + 3τ²) ≤ β1 f`, `β1 = 1.1`) at points with simultaneous high bending and shear (flange-web junction).

### 7.2 Plastic Development Coefficient (`γx`, `γy`) & Shape Coefficient (`α`)
- **Significance:** `γx, γy` account for partial plastic reserves in bending before collapse, allowing higher moment resistance than purely elastic limits while controlling permanent deformation.
- **Relation to shape coefficient:** Geometric shape coefficient `α = Wp / We`. `γ` satisfies `1.0 ≤ γ ≤ α`, capped by code/serviceability limits (e.g., `γx = 1.05`, `γy = 1.20` for rolled/welded Class S1/S2 I-sections; `γx = 1.0` for Class S4 or dynamically loaded beams).

### 7.3 Strength Failure vs. Global Instability; Is HSLA Steel Beneficial?
- **Strength failure:** Material stress reaches yield/rupture after mobilizing cross-sectional resistance.
- **Global (lateral-torsional) instability:** Sudden out-of-plane lateral shift and twist of the compression flange before reaching full section strength.
- **Is HSLA steel beneficial for elastic stability?** **Generally NO (or limited).** Elastic buckling depends on stiffness (`E`, `Iy`, `GJ`), which is nearly identical for all steel grades. Higher `fy` increases normalized slenderness `λ̄` and can worsen local/lateral buckling unless bracing or stiffness is increased.

### 7.4 Measures to Improve Global Stability of Beams (Most Effective First)
1. **Lateral bracing (MOST EFFECTIVE):** Adding lateral supports, secondary beams, or roof purlins reduces unbraced length `l1`, directly raising `φb` with minimal added steel weight.
2. **Section geometry:** Widen compression flange (larger `Iy`), adopt closed **box sections** (huge `GJ`), or use monosymmetric sections with a wider/thicker compression flange.
3. **Support & load detailing:** Provide torsional end restraints and apply loads near the shear center or bottom flange rather than top flange.

### 7.5 Local Stability: Beams vs. Compression Members
- **Similarity:** Both prevent premature plate buckling using width-to-thickness limits (`b1/t`, `h0/tw`), `εk = √(235/fy)` scaling, and stiffeners.
- **Stress gradient difference:** Beam flange is mostly uniform compression/tension while beam web has bending stress gradient (compression + tension) plus shear; columns have uniform axial compression (or `N + M`) with higher web compression.
- **Governing checks:** Beams couple with lateral-torsional buckling (`φb`) and shear-buckling web panels; columns couple with overall buckling (`φx`, `φy`).

### 7.6 Main Factors Affecting Global Stability of Beams [Exam Priority]
1. **Unbraced length `l1` & lateral/torsional restraints (strongest):** Larger `l1` sharply lowers `φb`; intermediate bracing raises `φb`.
2. **Cross-section dimensions & shape:** Larger `Iy` and `GJ` (box vs. open I-section) raise `φb`; deeper narrow beams buckle more easily.
3. **Load type & vertical position:** Top-flange loads destabilize (lower `φb`); bottom-flange or shear-center loads are more stable; concentrated mid-span loads are harsher than uniform loads.
4. **Bending moment distribution (`βb`):** Uniform moment is worst; moment gradients and reverse-curvature end moments raise `φb`.
5. **Initial imperfections & residual stress:** Sweep, twist, and welding residual stresses reduce inelastic stiffness.
- **Summary pattern:** `↑ l1`, `↑ (h/b)`, or top-flange load → `↓ φb` | `↑ Iy`, `↑ GJ`, or lateral bracing → `↑ φb`.

### 7.7 Flange-to-Web Weld Stresses in an I-Section Plate Girder
- **Longitudinal horizontal shear flow:** `v = V S1 / Ix` → shear stress in double fillet weld `τf = V S1 / (2 he Ix)` arising from moment gradient `dM/dx = V`.
- **Transverse compressive/bearing stress (where wheel/point loads act directly on flange):** `σf = ψ F / (2 he lz)`.
- **Combined weld check:** `√((σf / βf)² + τf²) ≤ ffw` (or `√(τw² + σz²) ≤ ffw`).

### 7.8 Local Stability in Design Standards & Web Stiffener Forms
- **Two tracks in GB 50017:** (a) Limit `b1/t` and `h0/tw` so plates do not buckle prematurely; (b) allow controlled post-buckling reserve for slender webs using stiffeners and reduced/effective web area.
- **Why rules vary:** Different edge boundary supports (free flange tip vs. supported web edges), stress gradients (compression, bending, shear), and post-buckling reserve (webs have high post-buckling reserve; unstiffened flanges have almost none).

| Stiffener Form | Primary Instability Mode Targeted |
| :--- | :--- |
| **Transverse intermediate stiffeners** (one-sided or pairs) | **Shear buckling** of web panels (subdivides web aspect ratio) and out-of-plane web breathing. |
| **Load-bearing / support stiffeners** | **Local web crippling / crushing** and localized buckling under concentrated reactions or heavy point loads. |
| **Longitudinal stiffeners** (at ~`1/5` to `1/4 h0` from compression flange) | **Bending buckling** of deep slender webs in the compression zone. |
| **Short / local stiffeners** | **Local patch / transverse buckling** directly under heavy moving/concentrated loads. |
