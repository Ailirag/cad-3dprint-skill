# FDM 3D-Printing Design Reference

Actionable tolerances, fastener tables, and DFM rules for `0.4 mm` nozzle FDM printers (Bambu Lab, Prusa, Voron, etc.).

## 1. Fit & Clearance Table (0.4 mm nozzle, 0.2 mm layers)

| Fit Type | Clearance (per side / radial) | Total Diametral Gap | Use Case |
| --- | --- | --- | --- |
| **Press-fit** | `0.00 – 0.08 mm` | `0.00 – 0.15 mm` | Permanent pins, bearings (use test coupon) |
| **Snug / Friction** | `0.10 – 0.15 mm` | `0.20 – 0.30 mm` | Lids, caps that stay put |
| **Slip / Sliding** | `0.15 – 0.20 mm` | `0.30 – 0.40 mm` | Mating walls, dovetails, Skådis hooks |
| **Loose / Easy** | `0.25 – 0.35 mm` | `0.50 – 0.70 mm` | Tool pockets, drop-in trays |
| **Bottle / Cylinder** | `0.75 – 1.00 mm` | `1.50 – 2.00 mm` | Glue bottles, cans, cylindrical holders |

- **Vertical holes (Z-axis)** print slightly undersized (~`0.1–0.2 mm`) due to filament squish; add `+0.2 mm` to nominal diameter for slip fit.
- **Horizontal holes (XY-axis)** sag at the top; use a **teardrop** profile (`45°` peak at top) for `Ø > 5 mm` when precision matters.
- **Elephant's foot**: Add a `0.3–0.4 mm` `45°` bottom chamfer on parts that must slide into a tight slot from the bed face.

## 2. Fasteners, Nuts & Heat-Set Inserts (mm)

| Thread | Clearance Hole | Close Fit Hole | Heat-Set Insert Bore (OD / Depth) | Hex Nut Width Across Flats (+0.3) | SHCS Head Ø / Height |
| --- | --- | --- | --- | --- | --- |
| **M2** | `2.4` | `2.2` | `3.2 / 4.0` | `4.3` | `3.8 / 2.0` |
| **M2.5** | `2.9` | `2.7` | `3.6 / 4.5` | `5.3` | `4.5 / 2.5` |
| **M3** | `3.4` | `3.2` | `4.0 / 5.5` | `5.8` | `5.5 / 3.0` |
| **M4** | `4.5` | `4.3` | `5.6 / 7.5` | `7.3` | `7.0 / 4.0` |
| **M5** | `5.5` | `5.3` | `6.4 / 9.0` | `8.3` | `8.5 / 5.0` |

- **Floating holes (counterbore over a through-hole)**: Instead of printing mid-air, add a `0.2 mm` (1 layer) sacrificial bridge membrane between the counterbore and the smaller bore, or use a `2-step` rectangular bridge slot.

## 3. Walls, Overhangs & Strength

- **Wall thickness**: Always `>= 1.6 mm` (4 perimeters at `0.4 mm`). Use `2.4–3.2 mm` for brackets/hooks under load.
- **Overhangs**: Keep unsupported overhangs `<= 45°` from vertical (`>= 45°` from horizontal). Use `45°` chamfers instead of large fillets on bottom edges facing the build plate (fillets start nearly horizontal and curl).
- **Bridges**: Unsupported flat bridges work cleanly up to `~20–25 mm` if anchored at both ends; never design an unsupported cantilever > `5 mm` without supports or a `45°` gusset (except inside mating locking zones!).
- **Layer anisotropy**: FDM parts are weakest **between Z layers** (roughly 40–60% of XY tensile strength). Always orient hooks, clips, and snap-arms **flat on the XY bed** so bending stress pulls along continuous XY extrusions, not across Z layer lines.
- **Stress concentrators**: Add `R >= 1.5–2.0 mm` fillets at internal corners where arms meet backplates.

## 4. Material Notes

- **PLA**: Stiff, accurate, great for jigs/trays; **creeping under constant spring load** and brittle for thin snap-fits.
- **PETG**: Slight flex, ideal for **snap-fits, clips, and Skådis hooks**; needs `+0.05–0.10 mm` extra clearance vs PLA due to stringing/ooze.
- **ABS / ASA**: Shrinks `~0.4–0.7%`; scale or add `+0.15 mm` to tight fits on large parts.

## 5. IKEA Skådis Standard (mm)

- **Panel thickness**: `5.0 mm`
- **Slot size**: `5.0 mm` wide × `15.0 mm` tall (vertical stadium, `R = 2.5 mm` ends)
- **Staggered grid**: `40.0 mm` horizontal pitch in row, `20.0 mm` vertical pitch between staggered rows (`40.0 mm` vertical same-column).
- **Hook dimensions**: `4.6 mm` width, `5.3 mm` neck depth, `5.0 mm` neck height, `4.5 mm` downward locking tab behind panel (`9.5 mm` total insertion height < `15.0 mm` slot).
