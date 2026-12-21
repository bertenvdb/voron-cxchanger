# Voron-CxChanger

A hotend changer with **front docks**, four tools first and eight later, for the Voron 2.4 and derived printers, based on [CxChanger](https://github.com/cx330-TXY/CxChanger) 6.11.

> [!WARNING]
> **Work in progress, not buildable yet.** The X carriage is not designed, the docks are not checked with the USB-C module, and nothing has been tested. Do not order or print from this repository yet.

## Key points

- Four tools first, eight later, docked at the front on a crossbar carried by replacement front idlers. Stock XY joints and frame.
- Docks taken from [CxChanger for RatRig](https://www.printables.com/model/1939260-cxchanger-for-ratrig). Whether the stations with USB-C modules fit on the crossbar, especially eight of them, is not verified.
- Y travel left with this crossbar and dock: not determined yet.
- CNC head mechanism with one shared extruder.
- USB-C on every hotend module; an ECAS04 collet for the tube is proposed.
- Cartographer probe.
- Toolhead umbilical in one piece: from the head past the rear right A/B drive and through the Z chain to the electronics bay.
- One enclosure as the inlet into the print chamber for the bowden tubes and tool umbilicals. It holds the electronics (a FYSETC Chameleon X5) and has room for eight modified Mellow MDM filament sensors.
- A 600 W power supply instead of the usual 200 W one.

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
| [`3D/Designs`](3D/Designs) | CAD: toolhead, docks, controller assembly, Chameleon X5 boards, filament motion sensor |
| [`3D/STL`](3D/STL) | Front idler and crossbar meshes, slicer project for the filament sensor |
| [`Code/klipper`](Code/klipper) | Klipper configuration, see below |
| [`Docs`](Docs) | [Sources](Docs/SOURCES.md) and [bill of materials](Docs/bom.csv) |
| [`Source Files`](Source%20Files) | Downloaded models that designs here are taken from |

## Klipper configuration

Copy [`Code/klipper/cxchanger`](Code/klipper/cxchanger) next to `printer.cfg` and add `[include cxchanger/cxchanger.cfg]`. It is written for two tools on purpose; add more by copying the per-tool blocks. It still assumes a CAN board per tool and one shared filament sensor, not the Chameleon X5, and has **not been tested**. Check `pins.cfg` and `docks.cfg` first: mainboard pins and dock coordinates are placeholders.

Found a problem? [Open an issue](https://github.com/bertenvdb/voron-cxchanger/issues/new/choose).

## Credits and license

[GPL-3.0](LICENSE), with the exceptions below. File-by-file origin and changes: [SOURCES.md](Docs/SOURCES.md).

- The hotend changer is designed by [cx330-TXY](https://github.com/cx330-TXY/CxChanger). Toolhead files also come from [minimal3dp/m3dp-changer](https://github.com/minimal3dp/m3dp-changer) and [ers-ye/cxchanger](https://github.com/ers-ye/cxchanger) (all GPL-3.0).
- Front idlers and crossbar adapters: [Khánh Nguyễn](https://www.printables.com/model/1919019-voron-24-cxchanger-front-adapter), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Front idler cover: [TheVoronModder](https://www.printables.com/model/678823-voron-24-trident-chunky-alpaca-tensioners), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Docks: [Jung Gun Ahn](https://www.printables.com/model/1939260-cxchanger-for-ratrig), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). **No commercial use.**
- Filament sensor (Mellow) and Chameleon X5 IO board (FYSETC): vendor files without a stated license, not covered by the GPL.
