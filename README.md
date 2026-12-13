# Voron-CxChanger

A 5-tool hotend changer with **rear docks** for the Voron 2.4 and derived printers, based on [CxChanger](https://github.com/cx330-TXY/CxChanger) 6.11.

> [!WARNING]
> **Work in progress, not buildable yet.** The rear docks are not designed and nothing has been tested. Do not order or print from this repository yet.

## Key points

- Docks at the rear, on the gantry. On a 350 about 300 mm of Y travel remains (from CAD, not measured).
- CNC head mechanism with one shared extruder.
- USB-C and PC4-M6 on every hotend module.
- Cartographer probe.
- Top hat rear wall with PC4-M6 and cable holes; electronics and filament sensors in a "fanny pack" behind it.

## Documentation

| Page | What you find there |
|---|---|
| [Design](https://github.com/bertenvdb/voron-cxchanger/wiki/Design) | How it fits together |
| [Electronics and wiring](https://github.com/bertenvdb/voron-cxchanger/wiki/Electronics-and-wiring) | Boards, wire counts, safety rules |
| [Build plan](https://github.com/bertenvdb/voron-cxchanger/wiki/Build-plan) | Conversion order that keeps a single printer usable |
| [Bill of materials](https://github.com/bertenvdb/voron-cxchanger/wiki/Bill-of-materials) | Parts for 5 tools |
| [Print list](https://github.com/bertenvdb/voron-cxchanger/wiki/Print-list) | What to print, and what not yet |
| [Roadmap](https://github.com/bertenvdb/voron-cxchanger/wiki/Roadmap) | Milestones; work items are in [Issues](https://github.com/bertenvdb/voron-cxchanger/issues) |
| [Changelog](https://github.com/bertenvdb/voron-cxchanger/wiki/Changelog) | What changed |

## Repository

| Folder | Contents |
|---|---|
| [`cad`](cad) | Head, docks, rear gantry, rear panel, fanny pack |
| [`stl`](stl) | Printable meshes |
| [`bom`](bom) | Bill of materials as CSV |
| [`firmware`](firmware) | Klipper reference configuration |
| [`builds`](builds) | Personal build logs. Not part of the design |

Found a problem? [Open an issue](https://github.com/bertenvdb/voron-cxchanger/issues/new/choose).

## Credits and license

[GPL-3.0](LICENSE). The hotend changer is designed by [cx330-TXY](https://github.com/cx330-TXY/CxChanger); files here also come from [minimal3dp/m3dp-changer](https://github.com/minimal3dp/m3dp-changer) and [ers-ye/cxchanger](https://github.com/ers-ye/cxchanger). File-by-file origin and changes: [SOURCES.md](SOURCES.md).
