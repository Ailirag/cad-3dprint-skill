# cad-3dprint-skill

Agent skill for parametric 3D CAD modeling and FDM 3D printing using **FreeCAD** Python API and **trimesh**.

Synthesized from community best practices (`murrayhack/text-to-freecad`, `jeanmalha/freecadskill`, `1kaiser/freecad-skill`) with strict headless validation:
- Measurement-first parameterization (`PARAMETERS` / `DERIVED` / `build_*()`)
- FDM tolerances, wall thickness multiples, and layer-orientation rules
- Single-solid & watertightness checks (`isValid`, `len(Solids) == 1`, `trimesh.is_watertight`)
- Mating & insertion-path collision checks against mock hardware
- Multi-view visual inspection + build-plate packing (`Z = 0`)

## Installation

### Antigravity
Copy `skills/cad-3dprint/SKILL.md` to `~/.gemini/config/skills/cad-3dprint/SKILL.md`.

### Skills CLI
```bash
npx skills add Ailirag/cad-3dprint-skill
```
