# Voron-CxChanger

An 8-tool hotend changer with **front docks** for the Voron 2.4 and derived printers, based on [CxChanger](https://github.com/cx330-TXY/CxChanger) 6.11.

> [!WARNING]
> **Work in progress, not buildable yet.** The X carriage is not designed, the dock is incomplete and not checked with the USB-C module, and nothing has been tested. Do not order or print from this repository yet.

## Key points

- Eight tools, docked at the front on a crossbar carried by replacement front idlers. Stock XY joints and frame.
- Dock drawn at about 31 mm per station. Whether USB-C modules fit at that spacing is not verified, and eight tools depend on it.
- Y travel left with this crossbar and dock: not determined yet.
- CNC head mechanism with one shared extruder.
- USB-C on every hotend module; an ECAS04 collet for the tube is proposed.
- Cartographer probe.
- Toolhead umbilical in one piece: from the head past the rear right A/B drive and through the Z chain to the electronics bay.
- Top hat rear wall with 8x PC4-M6 and cable holes; two tool controller boards and the filament sensors in a "fanny pack" behind it.
- A 600 W power supply instead of the usual 200 W one.
- Docks at the rear are parked as an option in [`alternatives/rear-docks`](alternatives/rear-docks).

## Documentation

| Page | What you find there |
|---|---|
| [Design](https://github.com/bertenvdb/voron-cxchanger/wiki/Design) | How it fits together |
| [Docks](https://github.com/bertenvdb/voron-cxchanger/wiki/Docks) | Front crossbar, dock, station spacing |
| [Electronics and wiring](https://github.com/bertenvdb/voron-cxchanger/wiki/Electronics-and-wiring) | Boards, wire counts, power, safety rules |
| [Build plan](https://github.com/bertenvdb/voron-cxchanger/wiki/Build-plan) | Conversion order that keeps a single printer usable |
| [Bill of materials](https://github.com/bertenvdb/voron-cxchanger/wiki/Bill-of-materials) | Parts for 8 tools |
| [Print list](https://github.com/bertenvdb/voron-cxchanger/wiki/Print-list) | What to print, and what not yet |
| [Roadmap](https://github.com/bertenvdb/voron-cxchanger/wiki/Roadmap) | Milestones; work items are in [Issues](https://github.com/bertenvdb/voron-cxchanger/issues) |
| [Changelog](https://github.com/bertenvdb/voron-cxchanger/wiki/Changelog) | What changed |

## Repository

| Folder | Contents |
|---|---|
| [`cad`](cad) | Head, dock, X carriage, rear panel, fanny pack |
| [`stl`](stl) | Printable meshes |
| [`bom`](bom) | Bill of materials as CSV |
| [`firmware`](firmware) | Klipper reference configuration |
| [`alternatives`](alternatives) | Parked options, not part of the current design |
| [`builds`](builds) | Personal build logs. Not part of the design |

Found a problem? [Open an issue](https://github.com/bertenvdb/voron-cxchanger/issues/new/choose).

## Credits and license

[GPL-3.0](LICENSE). The hotend changer is designed by [cx330-TXY](https://github.com/cx330-TXY/CxChanger); files here also come from [minimal3dp/m3dp-changer](https://github.com/minimal3dp/m3dp-changer) and [ers-ye/cxchanger](https://github.com/ers-ye/cxchanger). The dock is an own drawing, derived from a [CxChanger dock remix](https://www.printables.com/model/1904859-cxchanger-dock) (GPL-3.0). Exception: the front idler and crossbar parts in [`stl/crossbar`](stl/crossbar) are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), by Khánh Nguyễn and Zett. File-by-file origin and changes: [SOURCES.md](SOURCES.md).
