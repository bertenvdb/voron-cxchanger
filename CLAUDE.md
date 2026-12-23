# Voron-CxChanger

Hotend changer with front docks for the Voron 2.4 350, four tools first and eight later, based on CxChanger 6.11. Design phase: nothing has been printed or tested.

## Where things are

- Design documentation: the wiki, a **separate git repository**. Clone it next to this one: `git clone https://github.com/bertenvdb/voron-cxchanger.wiki.git`
- Work items: GitHub Issues, planned in the private project https://github.com/users/bertenvdb/projects/2 (`gh auth refresh -s project` once per machine). One-week sprints, no target date.
- CAD in `3D/Designs`. The printable parts of `controller_assembly.step` are exported to `3D/STL` with `3D/export_stl.py` (see its docstring); run it after changing the assembly.
- Bill of materials: `Docs/bom.csv`, with quantities for four and for eight tools.
- Origin and license of every file: `Docs/SOURCES.md`

## Rules

- All content in English.
- `README.md` stays a short index; details go in the wiki.
- `Docs/bom.csv` (CRLF line endings) and the wiki page Bill-of-materials must list the same parts.
- Every copied or derived file gets a line in `Docs/SOURCES.md`. CC BY-NC-SA files are not added. CC BY-NC files (the docks) stay marked as non-commercial.
- Design changes: add a dated entry to the wiki Changelog.
- Agree on the concept before working out an implementation.
- Never present a value derived from CAD as measured or tested.
- There is one printer and it has to keep printing: every conversion step needs a way back (wiki page Build-plan).
