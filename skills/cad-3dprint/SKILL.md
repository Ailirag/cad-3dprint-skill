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

## References & Helpers

- **[references/fdm-design-guide.md](references/fdm-design-guide.md)**: Clearance tables, M2–M5 fastener & heat-set insert dimensions, wall/overhang/bridge rules, material notes, and IKEA Skådis standard dimensions. Read before designing any mating feature.
- **[scripts/cad_helpers.py](scripts/cad_helpers.py)**: Reusable FreeCAD `Part` primitives (`make_rounded_box`, `make_stadium`, `make_skadis_panel_mock`), `validate_part()` (single-solid + interference + insertion-path sweep), and `export_stl()`.

## 1. Measurement-First & Parameterization

1. **Clarify before modeling** when orientation, mating hardware dimensions, or wall thicknesses are ambiguous. Never guess a mating standard (e.g., Skådis vertical vs. horizontal slots, panel thickness, screw size) without confirming.
2. **Structure every script cleanly**:
   - `PARAMETERS` block at the top (measured dimensions, clearances, nozzle/layer constraints, with source comments).
   - `DERIVED` block below it (clearances, outer dimensions, pitch offsets).
   - `build_*()` functions using only parameters and derived values (no magic numbers inside geometry functions).
3. **Separate use-orientation from print-orientation**:
   - Model each part in its natural **in-use coordinate frame** (mm, Z-up) so mating geometry and clearances are easy to reason about.
   - Rotate/pack parts onto the **print bed (`Z = 0`)** as a separate final step.
4. **Mark assumptions**: Any dimension not directly measured or provided by the user must be marked `# ASSUMED` in code and explicitly listed in the final response.

## 2. FreeCAD 1.1 Python API Pitfalls

- **Always run via `D:\Programs\FreeCAD\bin\python.exe`** (not bare `freecadcmd`, which can exit `0` even on Python exceptions).
- **Absolute paths**: Always pass absolute paths to `.write()` / `.export()` / `.read()`.
- **Method casing in FreeCAD 1.1**: Use lowercase `edge.tangentAt(t)` (not `TangentAt`).
- **Topological naming & booleans**:
  - Call `.removeSplitter()` after `.fuse()` / `.cut()` to clean coplanar seam edges before filleting.
  - Prefer rounded profiles (`make_rounded_box`, `make_stadium`) over fragile post-boolean edge fillets where possible.
  - When importing external `.step` hardware, measure its actual `BoundBox` in code — drawings and datasheets often disagree with real STEP geometry.

## 3. FDM Printability Rules (Summary)

- **Walls**: `>= 1.6 mm` (multiples of `0.4 mm` nozzle); `2.4–3.2 mm` for load-bearing brackets/hooks.
- **Clearances**: `0.30–0.40 mm` slip fit; `+1.5–2.0 mm` for cylindrical bottle pockets; `+0.20 mm` for vertical Z-holes; `0.6–0.9 mm` lead-in chamfers.
- **Anisotropy**: Print hooks, clips, and cantilever arms **flat on their side** so layer lines run along the load path (maximum strength, zero supports).
- **Never block mating paths**: Never add a `45°` print-support chamfer/gusset inside a locking or insertion zone (e.g., under a Skådis hook neck where the panel wall sits). If an overhang is unavoidable on an upright part, keep the locking geometry clean and note that minimal support is needed there.

## 4. Mandatory Headless Validation (Before Hand-Off)

1. **Geometry & Mesh Integrity**:
   - `shape.isValid() == True`
   - `len(shape.Solids) == 1` (2+ solids = stray boolean sliver or disconnected piece — fix before exporting).
   - `trimesh.load(stl).is_watertight == True`
2. **Mating & Insertion-Path Collision Check**:
   - Build a simplified mock solid of the mating hardware (e.g., `make_skadis_panel_mock()`).
   - Run `validate_part(shape, mock_mating=mock, insertion_offsets=[...])` to verify **zero interference** both when installed AND along the insertion/drop path.
3. **Visual Inspection**:
   - Render multi-view previews (isometric + **side/cross-section views of hooks, latches, and mating features**) and inspect them with `read_file`.
   - Snapshots verify arrangement and obvious defects, never exact dimensions — assert dimensions in code.
4. **Build-Plate Packing (when requested)**:
   - Orient every part for optimal strength and minimal/zero supports, shift to `Z_min = 0.0`, verify `len(combined.split()) == expected_count`, and render top-down + isometric bed previews.

## 5. Hand-Off Checklist

Always report to the user:
- Clickable `file://` links for each STL/STEP and the parametric source script.
- Verified dimensions, clearances, and any `# ASSUMED` values.
- Recommended print orientation and whether supports are needed (and where).
