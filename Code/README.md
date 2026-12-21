# Firmware

`klipper/reference` holds other people's configuration (front docks, 4 tools, microswitch probe). **Do not load it on a printer.** Details: [Firmware](https://github.com/bertenvdb/voron-cxchanger/wiki/Firmware).

`klipper/cxchanger` is this project's own configuration: copy it next to `printer.cfg` and add `[include cxchanger/cxchanger.cfg]`. It is written for two tools and a per-tool CAN board, and has **not been tested**. Check `pins.cfg` and `docks.cfg` first: mainboard pins and dock coordinates are placeholders.
