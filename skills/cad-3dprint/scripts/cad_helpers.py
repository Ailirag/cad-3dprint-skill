"""Reusable FreeCAD 1.1 Part helpers, collision/fit validators, and bed-packing utilities."""

import FreeCAD
import Part
import MeshPart


def make_rounded_box(dx, dy, dz, radius, pos=FreeCAD.Vector(0, 0, 0), fillet_z_only=True):
    """Create a box with filleted vertical edges (or all edges)."""
    box = Part.makeBox(dx, dy, dz, pos)
    if radius <= 0:
        return box
    if fillet_z_only:
        edges = [e for e in box.Edges if abs(e.tangentAt(e.FirstParameter).z) > 0.9]
    else:
        edges = box.Edges
    return box.makeFillet(radius, edges)


def make_stadium(width, length, height, pos=FreeCAD.Vector(0, 0, 0)):
    """Create a stadium (pill-shaped) prism along Y with width along X and height along Z."""
    r = width / 2.0
    straight = max(0.0, length - width)
    c1 = Part.makeCylinder(r, height, pos + FreeCAD.Vector(0, -straight / 2.0, 0))
    c2 = Part.makeCylinder(r, height, pos + FreeCAD.Vector(0, straight / 2.0, 0))
    if straight > 0:
        mid = Part.makeBox(width, straight, height, pos + FreeCAD.Vector(-r, -straight / 2.0, 0))
        return c1.fuse(c2).fuse(mid).removeSplitter()
    return c1


def make_skadis_panel_mock(cols=3, rows=3, thickness=5.0):
    """Create a simplified IKEA Skadis panel solid for hook insertion & fit collision tests."""
    w = cols * 40.0 + 20.0
    h = rows * 20.0 + 30.0
    panel = Part.makeBox(w, thickness, h, FreeCAD.Vector(-w / 2.0, -thickness, -h / 2.0))
    for r in range(rows):
        z = (r - (rows - 1) / 2.0) * 20.0
        x_off = 20.0 if (r % 2 == 1) else 0.0
        for c in range(cols):
            x = (c - (cols - 1) / 2.0) * 40.0 + x_off
            if abs(x) > w / 2.0 - 10.0:
                continue
            slot = make_stadium(5.0, 15.0, thickness + 2.0, FreeCAD.Vector(0, 0, 0))
            # Rotate stadium from XY-extruded-Z into XZ-extruded-Y
            slot.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(1, 0, 0), -90.0)
            slot.translate(FreeCAD.Vector(x, -thickness - 1.0, z))
            panel = panel.cut(slot)
    return panel.removeSplitter()


def validate_part(shape, name="Part", mock_mating=None, insertion_offsets=None):
    """Validate single-solid integrity, validity, and optional mating/insertion collisions.

    insertion_offsets: list of FreeCAD.Vector offsets from installed position to test
                       the insertion path (e.g. [Vector(0, 0, 5), Vector(0, 6, 5)]).
    """
    solids = shape.Solids
    bb = shape.BoundBox
    valid = shape.isValid()
    ok = valid and (len(solids) == 1)

    print(
        f"[{name}] valid={valid}, solids={len(solids)}, "
        f"vol={shape.Volume:.1f} mm3, "
        f"bbox=({bb.XLength:.2f} x {bb.YLength:.2f} x {bb.ZLength:.2f}) mm"
    )

    if mock_mating is not None:
        overlap = shape.common(mock_mating).Volume
        print(f"  -> installed interference={overlap:.4f} mm3")
        if overlap > 1e-2:
            ok = False
        if insertion_offsets:
            for off in insertion_offsets:
                moved = shape.copy()
                moved.translate(off)
                ov = moved.common(mock_mating).Volume
                print(f"  -> path offset ({off.x:.1f}, {off.y:.1f}, {off.z:.1f}) interference={ov:.4f} mm3")
                if ov > 1e-2:
                    ok = False

    if not ok:
        raise AssertionError(f"Validation failed for {name}")
    return True


def export_stl(shape, path, linear_deflection=0.05, angular_deflection=0.2):
    """Tessellate a Part.Shape and write STL to an absolute path."""
    mesh = MeshPart.meshFromShape(
        Shape=shape,
        LinearDeflection=linear_deflection,
        AngularDeflection=angular_deflection,
        Relative=False,
    )
    mesh.write(path)
    return mesh.CountFacets
