# Design work

| File | What |
|---|---|
| [voron-cxchanger.sc](voron-cxchanger.sc) | CAD project in progress: rear panel and docks |

## Frame, gantry and top hat model

Notes from a CAD model of the 350 frame with gantry, rails, idlers, belts, Z drives, panels, top hat, crossbar and the eight-station dock. **Nothing here has been measured on the printer.** The model was made with the previous plan of six tools; its dock already had eight stations.

### Fixed choices

- Top hat in 2020: four 130 mm uprights with a frame below and above; panels 103 mm high.
- Rear walls of printer and top hat black, each with the standard 147 x 42.5 mm cutout: at the top in the printer, at the bottom in the top hat.
- Deck panel black, all other panels clear. No bottom panel in the model.
- Front of the gantry: Chunky Alpaca idlers, crossbar, eight-station dock.

### Derived from the model: measure before relying on it

| What | Value |
|---|---|
| Crossbar (2020) length | 426 mm |
| Free length at the front of each Y extrusion, before the Y rail starts | 25 mm |
| Dock against the front of the crossbar (assumption), to the door | 13 mm, about 3 mm with 10 mm dock fans |
| Top hat rear wall, free height next to / above the cutout | 90 mm / 54 mm |
| Height left open by each cutout, with 40 mm of profile between them | 36 mm |
| A/B belts to crossbar and crossbar adapters | 5.1 mm |
| A/B belts to front door / rear wall | 13 mm / 2.6 mm |

### Check on the printed Alpaca parts

- The front Z belts cut about 1 mm into the Alpaca body, just above and below the belt clamp. The stock idler does not.
- The A and B belts touch the tension plate (0.6 mm) at the drawn tensioner position.
- Both can come from the estimated placement of the Alpaca parts in the model.

### How the model was built

- Official Voron 250 assembly extended to 350: extrusions 530 / 470 / 450 / 430 / 340 mm, rails 400 mm.
- 6 mm A/B belts, 9 mm Z belts and Z drives from the official assembly; front A/B loops moved to the Alpaca pulleys.
- Panels from the official 350 DXF files, 4 mm thick.
- Not drawn: fasteners, toolhead, skirts, door hinges.
