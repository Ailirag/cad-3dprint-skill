---
name: cad-3dprint
description: >-
  Parametric 3D CAD modeling and FDM 3D-printing workflow using FreeCAD Python
  API and trimesh. Use when designing, modifying, validating, or packing
  3D-printable parts, brackets, enclosures, pegboard (Skadis) holders, or
  mechanical assemblies to STL/STEP.
---

# Parametric CAD & FDM 3D-Printing Skill

Synthesized from community best practices (`murrayhack/text-to-freecad`, `jeanmalha/freecadskill`, `1kaiser/freecad-skill`) and adapted for headless FreeCAD 1.1 + `trimesh` validation on Windows.

## 1. Measurement-First & Parameterization

1. **Clarify before modeling** when orientation, mating hardware dimensions, or wall thicknesses are ambiguous. Never guess a mating standard (e.g., Skadis vertical vs. horizontal slots, panel thickness, screw size) without confirming.
2. **Structure every script cleanly**:
   - `PARAMETERS` block at the top (measured dimensions, clearances, printer nozzle/layer constraints, with source comments).
   - `DERIVED` block below it (clearances, outer dimensions, pitch offsets).
   - `build_*()` functions using only parameters and derived values (no magic numbers inside geometry functions).
3. **Separate use-orientation from print-orientation**:
   - Model each part in its natural **in-use coordinate frame** (mm, Z-up) so mating geometry and clearances are easy to reason about.
   - Rotate/pack parts onto the **print bed (`Z = 0`)** as a separate final step.
4. **Mark assumptions**: Any dimension not directly measured or provided by the user must be marked `# ASSUMED` in code and explicitly listed in the final response.

## 2. FDM Printability Defaults

- **Nozzle & walls**: Design walls as multiples of `0.4 mm` nozzle width; minimum structural wall `>= 1.6 mm` (`2.4–3.0 mm` for load-bearing brackets/troughs).
- **Clearances**:
  - Sliding/slip fit between mating walls: **`0.30–0.40 mm`** (`0.15 mm` is usually too tight on FDM).
  - Cylindrical bottle/tool pockets: **`+1.5 to +2.0 mm`** on diameter.
  - Pegboard/slot hooks: **`0.20 mm`** clearance per side (`4.6 mm` width for a `5.0 mm` slot); **`0.30 mm`** depth clearance on panel thickness.
  - Lead-in chamfers: **`0.6–0.9 mm`** on pins, tabs, and mating lips for easy insertion.
- **Layer anisotropy & print orientation**:
  - Print hooks, clips, and cantilever arms **flat on their side** whenever possible so layer lines run along the load path (maximum bending/shear strength, zero supports).
  - Never add a `45°` print-support chamfer/gusset inside a **mating or locking path** (e.g., under a Skadis hook neck where the panel wall must sit). If an overhang is unavoidable on an upright part, keep the locking geometry clean and note that minimal tree/normal support is needed there.
- **Overhangs & holes**:
  - Use `45°` chamfers or teardrop profiles for horizontal holes.
  - Rectangular/boxy items need `rounded_rect` pockets (stadium/half-round ends jam rectangular corners).

## 3. Mandatory Headless Validation (Before Hand-Off)

Run FreeCAD scripts via `D:\Programs\FreeCAD\bin\python.exe` (not bare `freecadcmd`, which can exit `0` even on Python exceptions). After every build:

1. **Geometry & Mesh Integrity**:
   - `shape.isValid() == True`
   - `len(shape.Solids) == 1` (2+ solids indicates a stray boolean sliver or disconnected piece — fix before exporting).
   - `trimesh.load(stl).is_watertight == True`
   - Print exact `BoundBox` extents and `Volume`.
2. **Mating & Insertion Collision Check (Critical)**:
   - When a part mates with hardware (e.g., Skadis panel, PCB, enclosure lid, bottle), **build a simplified mock solid of the mating hardware** in the script.
   - Verify **zero interference** (`part.common(mock).Volume < 1e-3`) in the **installed position** AND along the **insertion/drop path** (e.g., sliding a hook into a slot and dropping it `5 mm` down).
3. **Visual Inspection**:
   - Render multi-view previews (isometric + **side/cross-section views of hooks, latches, and mating features**) and inspect them with `read_file`.
   - Remember: snapshots verify **arrangement and obvious defects**, never exact dimensions — dimensions must be asserted in code.
4. **Build-Plate Packing (when requested)**:
   - Orient every part for optimal strength and minimal/zero supports.
   - Shift all parts to `Z_min = 0.0`, verify `len(combined.split()) == expected_count` and non-overlapping bounding boxes, and render a top-down + isometric bed preview.

## 4. Hand-Off Checklist

Always report to the user:
- Exact file paths (clickable `file://` links) for each STL/STEP and the parametric source script.
- Verified dimensions, clearances, and any `# ASSUMED` values.
- Recommended print orientation and whether supports are needed (and where).
