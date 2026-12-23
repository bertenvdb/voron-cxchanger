#!/usr/bin/env python3
"""Export the printable parts of 3D/Designs/controller_assembly.step to 3D/STL.

Run it again after changing the STEP file: only files whose content changed are
rewritten, so `git status` shows exactly the parts that changed.

    python3 3D/export_stl.py             # export everything that changed
    python3 3D/export_stl.py --check     # only report, write nothing

Output: 3D/STL/<Group>/<prefix>_<component>[_x<qty>].stl
  - <component> is the name in the Component column of 3D/Designs/README.md,
    lowercase, spaces replaced by underscores.
  - _x<qty> is added when the quantity is not 1 (one STL of one part).
  - A part made of several bodies is exported as one STL.
  - STL files in the three output folders that the README no longer lists are removed.
  - Coordinates are those of the assembly; units are mm.

Requirements: Python 3.9+ and the OpenCascade bindings from PyPI:

    python3 -m venv ~/.venvs/cxchanger-stl
    ~/.venvs/cxchanger-stl/bin/pip install cadquery-ocp-novtk
    ~/.venvs/cxchanger-stl/bin/python 3D/export_stl.py

The wheel needs libGL.so.1 and libX11.so.6 on the system (Debian: libgl1, libx11-6).
"""
import argparse
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True

from OCP.BRepBuilderAPI import BRepBuilderAPI_NurbsConvert
from OCP.BRepGProp import BRepGProp
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GProp import GProp_GProps
from OCP.IFSelect import IFSelect_RetDone
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label
from OCP.TDocStd import TDocStd_Document
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder
from OCP.BRepTools import BRepTools
from OCP.XCAFApp import XCAFApp_Application
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.collections import Sequence_TDF_Label

HERE = Path(__file__).resolve().parent
STEP = HERE / "Designs" / "controller_assembly.step"
README = HERE / "Designs" / "README.md"
OUT = HERE / "STL"

LINEAR_DEFLECTION = 0.01  # mm
ANGULAR_DEFLECTION = 0.1  # rad

# Groups: (folder under 3D/STL, filename prefix, group row in the README table)
GROUPS = {
    "enclosure": ("Enclosure", "enclosure_", "Enclosure"),
    "panels": ("Panels", "panels_", "Panels"),
    "fms": ("Filament motion sensors", "filament_motion_sensors_", "Filament motion sensors"),
}

# One entry per STL: (group, README component, [(part name in the STEP file, which bodies), ...])
#   all     every body of the part
#   main    the largest body
#   second  the second largest body
#   plug    the bodies that remain after main (after main and second, for 'plug2'); they are
#           all the same plug, and one of them is exported. With several sources the plugs of
#           all sources count together (the quantity in the README is the total).
PARTS = [
    ("enclosure", "Case", [("Case", "all")]),
    ("enclosure", "Main lid", [("Main Lid", "all")]),
    ("enclosure", "PSU lid", [("PSU Lid", "all")]),
    ("panels", "Frame", [("Frame", "all")]),
    ("panels", "Bowden panel", [("Bowden Panel", "main")]),
    ("panels", "Cable panel", [("Cable Panel", "main")]),
    ("panels", "Strain relief", [("Cable Panel", "second")]),
    ("panels", "Bowden plug", [("Bowden Panel", "plug"), ("FMS Cover", "plug")]),
    ("panels", "Cable plug", [("Cable Panel", "plug2")]),
    ("fms", "Assembly cover", [("FMS Cover", "main")]),
    ("fms", "PCB cover", [("pcb_cover", "all")]),
    ("fms", "Main body", [("main_body", "all")]),
    ("fms", "Rear cover", [("rear_cover", "all")]),
    ("fms", "Upper cover", [("upper_cover", "all")]),
    ("fms", "Switch sensor trigger block", [("switch_sensor_trigger_block", "all")]),
]


def label_name(label):
    attr = TDataStd_Name()
    return attr.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), attr) else ""


def load_parts(step_path):
    """Return {part name: shape placed in assembly coordinates} for every simple part."""
    app = XCAFApp_Application.GetApplication_s()
    doc = TDocStd_Document(TCollection_ExtendedString("XmlXCAF"))
    app.InitDocument(doc)
    reader = STEPCAFControl_Reader()
    reader.SetNameMode(True)
    if reader.ReadFile(str(step_path)) != IFSelect_RetDone:
        sys.exit(f"Cannot read {step_path}")
    reader.Transfer(doc)
    tool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    parts = {}

    def walk(label, location):
        target = label
        if tool.IsReference_s(label):
            target = TDF_Label()
            tool.GetReferredShape_s(label, target)
            location = location * tool.GetLocation_s(label)
        if tool.IsAssembly_s(target):
            comps = Sequence_TDF_Label()
            tool.GetComponents_s(target, comps)
            for i in range(1, comps.Length() + 1):
                walk(comps.Value(i), location)
        else:
            # CAD programs add ' (1)' to duplicate names; ignore that suffix
            name = re.sub(r" \(\d+\)$", "", label_name(target))
            parts.setdefault(name, []).append(tool.GetShape_s(target).Moved(location))

    free = Sequence_TDF_Label()
    tool.GetFreeShapes(free)
    from OCP.TopLoc import TopLoc_Location
    for i in range(1, free.Length() + 1):
        walk(free.Value(i), TopLoc_Location())
    return parts


def solids(shape):
    found = []
    exp = TopExp_Explorer(shape, TopAbs_SOLID)
    while exp.More():
        found.append(exp.Current())
        exp.Next()
    return found


def volume(shape):
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape, props)
    return props.Mass()


def compound(shapes):
    comp = TopoDS_Compound()
    builder = BRep_Builder()
    builder.MakeCompound(comp)
    for s in shapes:
        builder.Add(comp, s)
    return comp


def pick(part_shape, which):
    """Return (shape to export, bodies it stands for)."""
    bodies = sorted(solids(part_shape), key=volume, reverse=True)
    if which == "all":
        return compound(bodies), [bodies]
    if which == "main":
        return bodies[0], [bodies[:1]]
    if which == "second":
        return bodies[1], [bodies[1:2]]
    rest = bodies[2:] if which == "plug2" else bodies[1:]
    return rest[0], [rest]


def stl_bytes(shape):
    # Some cone faces (countersinks) are skipped by the mesher and would leave holes in
    # the STL. Converting the surfaces to NURBS first avoids that.
    shape = BRepBuilderAPI_NurbsConvert(shape, True).Shape()
    BRepTools.Clean_s(shape)
    BRepMesh_IncrementalMesh(shape, LINEAR_DEFLECTION, False, ANGULAR_DEFLECTION, True)
    writer = StlAPI_Writer()
    writer.ASCIIMode = False
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "part.stl"
        writer.Write(shape, str(path))
        return path.read_bytes()


def readme_rows():
    """Rows of the component table of 3D/Designs/README.md: {(group row, component): qty}."""
    rows, group = {}, None
    for line in README.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 3 or not cells[0].startswith("&emsp;"):
            continue
        depth = cells[0].count("&emsp;")
        name = cells[0].replace("&emsp;", "").replace("*", "").strip()
        if depth == 1:
            group = name.split(" (")[0]  # 'Filament motion sensor (modified ...)' -> 'Filament motion sensor'
        elif depth >= 2:
            rows[(group, name)] = int(cells[1]) if cells[1].isdigit() else 1
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="report only, write nothing")
    args = ap.parse_args()

    rows = readme_rows()
    parts = load_parts(STEP)
    problems, exported = [], set()
    counts = {"new": 0, "changed": 0, "unchanged": 0}

    for group, component, sources in PARTS:
        folder, prefix, readme_group = GROUPS[group]
        qty = rows.get((readme_group, component))
        if qty is None:
            problems.append(f"'{component}' is not under '{readme_group}' in {README.name}")
            continue
        missing = [n for n, _ in sources if n not in parts]
        if missing:
            problems.append(f"{component}: part '{missing[0]}' not found in {STEP.name}")
            continue
        shape, bodies = None, []
        for step_name, which in sources:
            picked, found = pick(parts[step_name][0], which)
            shape = shape or picked
            bodies += found[0]
        if any(w.startswith("plug") for _, w in sources):
            if len(bodies) != qty:
                problems.append(f"{component}: README says {qty}, the model has {len(bodies)}")
            vols = [volume(b) for b in bodies]
            if max(vols) - min(vols) > 0.001 * max(vols):
                problems.append(f"{component}: the plugs in the model are not all the same")
        name = prefix + component.lower().replace(" ", "_") + (f"_x{qty}" if qty != 1 else "") + ".stl"
        path = OUT / folder / name
        exported.add(path)
        data = stl_bytes(shape)
        state = "new" if not path.exists() else ("unchanged" if path.read_bytes() == data else "changed")
        counts[state] += 1
        print(f"{state:9} {path.relative_to(HERE)}")
        if state != "unchanged" and not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)

    listed = {(GROUPS[grp][2], comp) for grp, comp, _ in PARTS}
    for (g, c), _ in rows.items():
        if g in {v[2] for v in GROUPS.values()} and (g, c) not in listed:
            problems.append(f"README row '{c}' under '{g}' is not exported by this script")
    # STL files in the three output folders that are no longer produced are removed
    for folder, _, _ in GROUPS.values():
        for old in sorted((OUT / folder).glob("*.stl")):
            if old not in exported:
                print(f"{'removed' if not args.check else 'obsolete':9} {old.relative_to(HERE)}")
                counts["removed"] = counts.get("removed", 0) + 1
                if not args.check:
                    old.unlink()

    print(f"\n{counts['new']} new, {counts['changed']} changed, {counts['unchanged']} unchanged, "
          f"{counts.get('removed', 0)} removed")
    for p in problems:
        print("WARNING:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
