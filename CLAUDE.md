# Voron-CxChanger

8-tool hotend changer with front docks for the Voron 2.4 350, based on CxChanger 6.11. Design phase: nothing has been printed or tested.

## Where things are

- Design documentation: the wiki, a **separate git repository**. Clone it next to this one: `git clone https://github.com/bertenvdb/voron-cxchanger.wiki.git`
- Work items: GitHub Issues, planned in the private project https://github.com/users/bertenvdb/projects/2 (`gh auth refresh -s project` once per machine). One-week sprints, no target date.
- Personal build log, CAD work and model measurements: `builds/bertenvdb/`
- Origin and license of every file: `SOURCES.md`

## Rules

- All content in English.
- `README.md` stays a short index; details go in the wiki. Personal things only in `builds/<name>/`.
- `bom/bom.csv` (CRLF line endings) and the wiki page Bill-of-materials must list the same parts.
- Every copied or derived file gets a line in `SOURCES.md`. CC BY-NC-SA files are not added.
- Design changes: add a dated entry to the wiki Changelog and update `builds/bertenvdb/status.md`.
- Agree on the concept before working out an implementation.
- Never present a value derived from CAD as measured or tested.
- There is one printer and it has to keep printing: every conversion step needs a way back (wiki page Build-plan).

## Main open risk

Eight stations on the 249 mm dock are about 31 mm apart. Whether the USB-C module fits at that spacing is not checked (issue #6).
