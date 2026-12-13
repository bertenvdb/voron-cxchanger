# Docks at the rear (parked)

The design now uses [front docks](https://github.com/bertenvdb/voron-cxchanger/wiki/Docks). This folder keeps what was collected for a rear layout, in case the front position turns out to be too much in the way.

**No rear dock CAD exists in any of the sources.** It would have to be designed.

## What a rear layout needs

The layout from [ers-ye](https://github.com/ers-ye/cxchanger) moves the changer to the rear side of the X beam, with its own XY joints.

Position relative to the centre of the Y carriage (+ is rearward), measured from CAD:

| | Stock 2.4 with StealthBurner | ers-ye rear layout |
|---|---:|---:|
| X beam centre | +16 mm | -35 mm |
| Nozzle | -36 mm | +10 mm |

Nozzle reach moves about 46 mm rearward. With unchanged Y endstops and limits about 300 mm of usable Y remains. Not measured on a printer.

## Files

| Folder | Contents |
|---|---|
| `cad/cnc-xy-plates` | CNC XY plates for the rear layout |
| `cad/rear-gantry-assembly-250.step` | Assembled gantry, 250 size, no docks |
| `stl/rear-printed-parts.stl` | Unsorted printed parts; needs mesh repair |
| `firmware/rear-dock-motion-parameters.cfg` | Front motion values mirrored, not verified |

Origin of every file: [SOURCES.md](../../SOURCES.md).
