# Sources

Where every collected file came from. All copied sources are GPL-3.0.

**Modified in December 2026:** non-English names inside STEP files and comments in `toolchange.cfg` were translated into English, files were renamed and moved, and one STL was exported from a STEP assembly. Geometry and code are unchanged.

| Source | Commit | License |
|---|---|---|
| [cx330-TXY/CxChanger](https://github.com/cx330-TXY/CxChanger) | f5e88ce (2026-09-29) | GPL-3.0 |
| [minimal3dp/m3dp-changer](https://github.com/minimal3dp/m3dp-changer) | 85e463b (2026-11-01) | GPL-3.0 |
| [ers-ye/cxchanger](https://github.com/ers-ye/cxchanger) | bb4e26e (2026-12-10) | GPL-3.0 |

## cx330-TXY/CxChanger

| File here | Original | Remarks |
|---|---|---|
| `firmware/klipper/reference/upstream/printer.cfg` | `EN-translation/klipper/printer-EN.cfg` | upstream English version |
| `firmware/klipper/reference/upstream/calibration.cfg` | `EN-translation/klipper/calibration-EN.cfg` | upstream English version |
| `firmware/klipper/reference/upstream/toolchange.cfg` | `klipper/toolchange.cfg` | current version, translated here; code unchanged |
| `LICENSE` | `LICENSE` |  |

## minimal3dp/m3dp-changer

| File here | Original | Remarks |
|---|---|---|
| `cad/toolhead/printhead-6.11.step` | `m3dp/cad/printhead-6.11-corrected-EN.STEP` | corrected upstream 6.11 head; names translated to English |
| `cad/toolhead/parts/p1-top-magnet-plate.step` | `m3dp/cad/m3dp_cnc_6_p1.step` | names translated to English |
| `cad/toolhead/parts/p2-spring-support-plate.step` | `m3dp/cad/m3dp_cnc_6_p2.step` | names translated to English |
| `cad/toolhead/parts/p3-cover-left.step` | `m3dp/cad/m3dp_cnc_6_p3.step` | names translated to English |
| `cad/toolhead/parts/p4-cover-right.step` | `m3dp/cad/m3dp_cnc_6_p4.step` | names translated to English |
| `cad/toolhead/parts/p5-back-plate-trident.step` | `m3dp/cad/m3dp_cnc_6_p5.step` | names translated to English |
| `cad/toolhead/parts/p6-swing-lever-outer.step` | `m3dp/cad/m3dp_cnc_6_p6.step` | names translated to English |
| `cad/toolhead/parts/p7-swing-lever-inner.step` | `m3dp/cad/m3dp_cnc_6_p7.step` | names translated to English |
| `cad/toolhead/parts/p8-swing-arm-printed-one-piece.step` | `m3dp/cad/m3dp_cnc_6_p8.step` | names translated to English |
| `cad/toolhead/parts/all-parts.step` | `m3dp/cad/m3dp_cnc_6.11.step` | names translated to English |
| `cad/dock/front-dock-4-station-6.11.step` | `m3dp/cad/dock-6.11-EN.STEP` | upstream front dock, 30 mm pitch; names translated to English |
| `cad/dock/two-station-module/two-station-dock.step` | `m3dp/cad/printed-6.11/voron-integration/dock/two-station-raised-rail-dock-prototype.step` | front-mounted prototype |
| `cad/dock/two-station-module/two-station-dock.FCStd` | `m3dp/cad/printed-6.11/voron-integration/dock/two-station-raised-rail-dock-prototype.FCStd` | FreeCAD source |
| `cad/dock/two-station-module/fan-retainer-left.step` | `m3dp/cad/printed-6.11/voron-integration/dock/fan-retainer-left.step` | front-mounted prototype |
| `cad/dock/two-station-module/fan-retainer-left.FCStd` | `m3dp/cad/printed-6.11/voron-integration/dock/fan-retainer-left.FCStd` | FreeCAD source |
| `cad/dock/two-station-module/fan-retainer-middle.step` | `m3dp/cad/printed-6.11/voron-integration/dock/fan-retainer-middle.step` | front-mounted prototype |
| `cad/dock/two-station-module/fan-retainer-middle.FCStd` | `m3dp/cad/printed-6.11/voron-integration/dock/fan-retainer-middle.FCStd` | FreeCAD source |
| `cad/dock/two-station-module/fan-retainer-right.step` | `m3dp/cad/printed-6.11/voron-integration/dock/fan-retainer-right.step` | front-mounted prototype |
| `cad/dock/two-station-module/fan-retainer-right.FCStd` | `m3dp/cad/printed-6.11/voron-integration/dock/fan-retainer-right.FCStd` | FreeCAD source |
| `cad/dock/two-station-module/notes.md` | `m3dp/cad/printed-6.11/voron-integration/dock/modular-dock-notes.md` | unchanged; its relative links refer to files in the source repo |
| `cad/dock/front-rail/front-rail-support-left.step` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-left.step` | never printed or tested |
| `cad/dock/front-rail/front-rail-support-left.FCStd` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-left.FCStd` | FreeCAD source |
| `stl/dock/front-rail-support-left.stl` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-left.stl` |  |
| `cad/dock/front-rail/front-rail-support-right.step` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-right.step` | never printed or tested |
| `cad/dock/front-rail/front-rail-support-right.FCStd` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-right.FCStd` | FreeCAD source |
| `stl/dock/front-rail-support-right.stl` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-right.stl` |  |
| `cad/dock/front-rail/front-gantry-fit-coupon.step` | `m3dp/cad/printed-6.11/voron-integration/rail/front-gantry-fit-coupon.step` | never printed or tested |
| `cad/dock/front-rail/front-gantry-fit-coupon.FCStd` | `m3dp/cad/printed-6.11/voron-integration/rail/front-gantry-fit-coupon.FCStd` | FreeCAD source |
| `stl/coupons/front-gantry-fit-coupon.stl` | `m3dp/cad/printed-6.11/voron-integration/rail/front-gantry-fit-coupon.stl` |  |
| `cad/dock/front-rail/notes.md` | `m3dp/cad/printed-6.11/voron-integration/rail/front-rail-support-notes.md` | unchanged; the scripts it mentions are in the source repo |
| `cad/dock/front-rail/REFERENCE-ATTRIBUTION.md` | `m3dp/cad/printed-6.11/voron-integration/rail/REFERENCE-ATTRIBUTION.md` | unchanged; the supports are built on [VoronDesign/Voron-2](https://github.com/VoronDesign/Voron-2) geometry (GPL-3.0) |
| `stl/hotend-module/hotend-holder.stl` | `stl/hotend-holder.stl` | unmodified upstream geometry |
| `stl/dock/two-station-dock.stl` | `stl/two-station-dock.stl` |  |
| `stl/dock/fan-retainer-left.stl` | `stl/fan-retainer-left.stl` |  |
| `stl/dock/fan-retainer-middle.stl` | `stl/fan-retainer-middle.stl` |  |
| `stl/dock/fan-retainer-right.stl` | `stl/fan-retainer-right.stl` |  |
| `stl/coupons/insert-coupon-4p3.stl` | `stl/coupons/insert-coupon-4p3.stl` |  |
| `stl/coupons/insert-coupon-4p4.stl` | `stl/coupons/insert-coupon-4p4.stl` |  |
| `stl/coupons/insert-coupon-4p5.stl` | `stl/coupons/insert-coupon-4p5.stl` |  |
| `stl/coupons/insert-coupon-4p6.stl` | `stl/coupons/insert-coupon-4p6.stl` |  |
| `stl/coupons/insert-coupon-4p7.stl` | `stl/coupons/insert-coupon-4p7.stl` |  |
| `stl/coupons/2510-cage-fit-coupon.stl` | `stl/coupons/2510-cage-fit-coupon.stl` |  |
| `stl/coupons/raised-2020-saddle-fit-coupon.stl` | `stl/coupons/raised-2020-saddle-fit-coupon.stl` |  |

## ers-ye/cxchanger

| File here | Original | Remarks |
|---|---|---|
| `cad/toolhead/experimental/top-magnet-plate-test-revision.step` | [`6.11 cnc.zip`](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/6.11%20cnc.zip), one member (Chinese name) | marked as a test revision by its author; names translated to English |
| `cad/toolhead/experimental/swing-arm-layout2-front-cutout.step` | [`6.11 cnc.zip`](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/6.11%20cnc.zip), one member (Chinese name) | variant; names translated to English |
| `alternatives/rear-docks/cad/cnc-xy-plates/rear-universal-carbon-aluminium.step` | `Rear-Mounted-CNC-Version/Rear CNC Carbon Fiber and Aluminum Universal.step` | names translated to English |
| `alternatives/rear-docks/cad/cnc-xy-plates/rear-upper-left-m3.step` | `Rear-Mounted-CNC-Version/Rear Upper Left M3.step` | names translated to English |
| `alternatives/rear-docks/cad/cnc-xy-plates/rear-upper-right-m3.step` | `Rear-Mounted-CNC-Version/Rear Upper Right M3.step` | names translated to English |
| `alternatives/rear-docks/cad/cnc-xy-plates/rear-lower-left-m3-variant-1.step` | `Rear-Mounted-CNC-Version/Rear Lower Left M3 (Variant 1).step` | names translated to English |
| `alternatives/rear-docks/cad/cnc-xy-plates/rear-lower-left-m3-variant-2.step` | `Rear-Mounted-CNC-Version/Rear Lower Left M3 (Variant 2).step` | names translated to English |
| `alternatives/rear-docks/cad/rear-gantry-assembly-250.step` | [rear-variant `.7z` archive](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/%E5%90%8E%E7%BD%AE%E6%8D%A2%E7%83%AD%E7%AB%AF/%E5%90%8E%E7%BD%AE%E6%8D%A2%E7%83%AD%E7%AB%AFsb%E5%A4%96%E5%A3%B3%E7%89%88%E6%9C%AC.7z), the only STEP file inside | 250-size gantry, no docks; names translated to English |
| `alternatives/rear-docks/stl/rear-printed-parts.stl` | [original file (Chinese name)](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/%E5%90%8E%E7%BD%AE%E6%8D%A2%E7%83%AD%E7%AB%AF/%E5%90%8E%E7%BD%AE%E6%8D%A2%E7%83%AD%E7%AB%AF%E5%AE%8C%E6%95%B4%E5%85%A8%E5%A5%97%20%E4%BF%AE%E5%A4%8D%E7%89%88%E6%9C%AC.stl) | 15 separate bodies, unlabelled |

## Derived here

| File | Derived from |
|---|---|
| `stl/toolhead/part-cooling-duct.stl` | Mesh export of the part "Part cooling duct (modified)" in `cad/toolhead/printhead-6.11.step` |
| `alternatives/rear-docks/firmware/rear-dock-motion-parameters.cfg` | Translation of the [rear dock motion parameter file](https://github.com/ers-ye/cxchanger/blob/bb4e26ea08d43a7905fb593b8b97678d546fd319/%E5%90%8E%E7%BD%AE%E6%8D%A2%E7%83%AD%E7%AB%AF/dock_motion_parameters.txt) (ers-ye) |

## Looked at, not copied

| Source | Why |
|---|---|
| [Printables: CxChanger front adapter](https://www.printables.com/model/1919019-voron-24-cxchanger-front-adapter) by Khánh Nguyễn | Crossbar bracket for six tools on "Chunky Alpaca" front idlers. No license shown on the page; link only |
| [MakerWorld cx330MOD, USB-C + Bowden module](https://makerworld.com/en/models/3136895-multi-color-hotend-module-for-heat-exchanger-cx330) | CC BY-NC-SA, so not redistributed here. Needed for this build |
| [windy0220/VoronTrident-MultiHotend](https://github.com/windy0220/VoronTrident-MultiHotend) @ `5296535` | No license file. Five-tool Klipper config for the USB-C modules |
| [Twenty-oz/The-Mothership](https://github.com/Twenty-oz/The-Mothership) @ `0b962dd` | Only a README and placeholders; no license |
| [alans3dlab/toolhead-350-changer](https://github.com/alans3dlab/toolhead-350-changer) @ `2833417` | Dock is fixed to the frame, not to the gantry |
| [jaak0b/Ronin](https://github.com/jaak0b/Ronin) @ `88ff8c3` | Own coupling and backplate; nothing interchanges with CxChanger |
