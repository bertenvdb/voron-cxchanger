# X carriage and probe

**Open decision.** The [front rail supports](../dock/front-rail) come from a build that uses TAP, with an 11 mm adapter between TAP and the CNC back plate. That sets how far the head, and therefore the dock, sits from the X beam.

In the source CAD the nozzle is about 42 mm in front of the face of the X rail carriage block.

## Option A: own carriage with Cartographer

A printed part between the X rail and the CNC back plate that does three things:

1. **Same nozzle depth as the source** (TAP plus 11 mm), or the rail position has to be recalculated. Less depth means the parked nozzles move back towards the bed.
2. **Belt anchoring.** In the source the belts are held by TAP, not by the back plate.
3. **Cartographer mount.** The 6.11 head assembly contains an eddy probe of the BTT Eddy type ([printhead-6.11.step](../toolhead/printhead-6.11.step)), a useful starting position. Check coil height and surrounding metal against the Cartographer requirements, and clearance to the docks.

## Option B: TAP, as in the source

No carriage to design, and rail, adapter and duct exist as CAD in [minimal3dp/m3dp-changer](https://github.com/minimal3dp/m3dp-changer), made for the Chaoticlab CNC TAP V2. Other TAP variants need their own check. Nothing there has been physically qualified. Cartographer is then not the probe.

To check for TAP: docking forces against the TAP magnets.
