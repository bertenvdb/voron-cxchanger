# Sources

Origin and license of the files in this repository that are not entirely own work, plus the own designs that could be mistaken for someone else's. The repository is GPL-3.0 ([LICENSE](../LICENSE)) **except where a section below says otherwise**.

## CxChanger and derivatives (GPL-3.0)

| Source | Commit |
|---|---|
| [cx330-TXY/CxChanger](https://github.com/cx330-TXY/CxChanger) | f5e88ce (2026-09-29) |
| [minimal3dp/m3dp-changer](https://github.com/minimal3dp/m3dp-changer) | 85e463b (2026-11-01) |
| [ers-ye/cxchanger](https://github.com/ers-ye/cxchanger) | bb4e26e (2026-12-10) |

Modified in December 2026: non-English names inside STEP files were translated into English, and files were renamed and moved. Geometry is unchanged.

| File here | Original | Remarks |
|---|---|---|
| `LICENSE` | cx330-TXY: `LICENSE` | |
| `3D/Designs/toolhead/printhead-6.11.step` | minimal3dp: `m3dp/cad/printhead-6.11-corrected-EN.STEP` | corrected upstream 6.11 head |
| `3D/Designs/toolhead/parts/p1-top-magnet-plate.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p1.step` | |
| `3D/Designs/toolhead/parts/p2-spring-support-plate.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p2.step` | |
| `3D/Designs/toolhead/parts/p3-cover-left.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p3.step` | |
| `3D/Designs/toolhead/parts/p4-cover-right.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p4.step` | |
| `3D/Designs/toolhead/parts/p5-back-plate-trident.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p5.step` | |
| `3D/Designs/toolhead/parts/p6-swing-lever-outer.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p6.step` | |
| `3D/Designs/toolhead/parts/p7-swing-lever-inner.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p7.step` | |
| `3D/Designs/toolhead/parts/p8-swing-arm-printed-one-piece.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6_p8.step` | |
| `3D/Designs/toolhead/parts/all-parts.step` | minimal3dp: `m3dp/cad/m3dp_cnc_6.11.step` | |
| `3D/Designs/toolhead/experimental/top-magnet-plate-test-revision.step` | ers-ye: [`6.11 cnc.zip`](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/6.11%20cnc.zip), one member (Chinese name) | marked as a test revision by its author |
| `3D/Designs/toolhead/experimental/swing-arm-layout2-front-cutout.step` | ers-ye: [`6.11 cnc.zip`](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/6.11%20cnc.zip), one member (Chinese name) | variant |
| `Code/klipper/cxchanger/macros/dock.cfg`, `Code/klipper/cxchanger/docks.cfg` (motion parameters) | cx330-TXY: [`klipper/toolchange.cfg`](https://github.com/cx330-TXY/CxChanger/blob/main/klipper/toolchange.cfg) | motion sequence modelled on it, rewritten for this configuration |

## Front idlers and crossbar adapters (CC BY 4.0)

| File here | Author | Source |
|---|---|---|
| `3D/STL/crossbar/front_idler_body_x2.stl` | Khánh Nguyễn | [Voron 2.4 CxChanger front adapter](https://www.printables.com/model/1919019-voron-24-cxchanger-front-adapter) |
| `3D/STL/crossbar/front_idler_tension_plate_x2.stl` | Khánh Nguyễn | same |
| `3D/STL/crossbar/front_idler_bearing_pack_x2.stl` | Khánh Nguyễn | same |
| `3D/STL/crossbar/crossbar_adapter_left.stl` | Khánh Nguyễn | same |
| `3D/STL/crossbar/crossbar_adapter_right.stl` | Khánh Nguyễn | same |

The front adapter is a remix of the Chunky Alpaca tensioners below. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Some files are renamed.

## Front idler cover (CC BY 4.0)

| File here | Author | Source |
|---|---|---|
| `3D/STL/crossbar/[a]_front_idler_tension_plate_cover_x2.stl` | TheVoronModder | [Voron 2.4 / Trident "Chunky Alpaca" tensioners](https://www.printables.com/model/678823-voron-24-trident-chunky-alpaca-tensioners) |

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The file is renamed.

## Docks (CC BY-NC 4.0, no commercial use)

| File here | Original | Changes |
|---|---|---|
| `Source Files/cx_changer_for_ratrig.step` | [CxChanger for RatRig](https://www.printables.com/model/1939260-cxchanger-for-ratrig) by Jung Gun Ahn (@JungGunAhn_908912) | renamed |
| `3D/Designs/docks.step` | same | docks extracted from the model |

License: [Creative Commons Attribution-NonCommercial 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

## Vendor files without a license (not GPL)

No license is stated for these, so this repository grants no rights to them.

| File here | Owner | Source | Changes |
|---|---|---|---|
| `3D/Designs/filament_motion_sensor/encoder_5_3.5mm.stp` | Mellow | [Mellow FLY-MDM documentation](https://mellow.klipper.cn/en/docs/ProductDoc/ExtensionBoard/fly-mdm/build) | none |
| `3D/STL/cxchanger.3mf` (filament sensor housing parts) | Mellow (original design) | same | modified; the file is a work-in-progress OrcaSlicer project |
| `3D/Designs/chameleon x5/Chameleon X5 - IO Board.step` | FYSETC | [FYSETC/CHAMELEON_X5](https://github.com/FYSETC/CHAMELEON_X5) `X5 IO Board/X5_IO_V1B.step` | renamed |

## Own work

| File | Remarks |
|---|---|
| `3D/Designs/chameleon x5/Chameleon X5 - Main Board.step` | generated with Claude from the board documentation |
| `3D/Designs/Controller Assembly.step` | own design; includes vendor models that are not covered by the GPL: a McMaster-Carr fan, and circuit board parts that appear to come from the FYSETC IO board file |
