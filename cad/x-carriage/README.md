# X carriage and probe

**Open decision.** How far the head sits from the X beam decides where the parked nozzles end up. With the current crossbar bracket and [dock](../dock), that depth has not been determined yet.

## Option A: own carriage with Cartographer

A printed part between the X rail and the CNC back plate that does three things:

1. **Nozzle depth that matches the crossbar and dock.** To be determined in CAD.
2. **Belt anchoring.** In the upstream builds the belts are held by TAP, not by the back plate.
3. **Cartographer mount.** The 6.11 head assembly contains an eddy probe of the BTT Eddy type ([printhead-6.11.step](../toolhead/printhead-6.11.step)), a useful starting position. Check coil height and surrounding metal against the Cartographer requirements, and clearance to the dock.

## Option B: TAP

No carriage to design for the probe, but the depth still has to be checked against this crossbar and dock. Cartographer is then not the probe. Also check docking forces against the TAP magnets.
