# Designs

## tools_and_docks

Four dock stations at a pitch of 30 mm, 120 mm wide, extracted from [CxChanger for RatRig](https://www.printables.com/model/1939260-cxchanger-for-ratrig) (CC BY-NC 4.0, no commercial use). File: [`tools_and_docks.step`](tools_and_docks.step). Origin: [SOURCES.md](../../Docs/SOURCES.md).

Components in the file. The whole file is one part (`docks`) of 77 separate bodies, listed from large to small. **The names of the station parts are provisional: rename them as they should appear in the file names of the STL export.**

| Component                  | Qty | Name in STEP file            |
| -------------------------- | ---:| ---------------------------- |
| &emsp;**Docks**            |     |                              |
| &emsp;&emsp;Dock body      | 1   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part A | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part B | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part C | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part D | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part E | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part F | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part G | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part H | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part I | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part J | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part K | 12  | (separate bodies in `docks`) |
| &emsp;&emsp;Station part L | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part M | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part N | 4   | (separate bodies in `docks`) |
| &emsp;&emsp;Station part O | 12  | (separate bodies in `docks`) |

## controller_assembly

Enclosure that is mounted on the back of the top hat. It holds the Chameleon X5 main board and IO board, and has room for eight Mellow MDM filament runout/motion sensors. The MDM is modified so that eight fit side by side in the space of the standard cutout in the rear wall of the Voron 2.4. The rear wall of this top hat has the same cutout, but at the bottom of the panel. The enclosure therefore closes the print chamber and is the inlet for eight tools (bowden tube and umbilical). A 2510 fan cools the electronics.

File: [`controller_assembly.step`](controller_assembly.step). The IO board model comes from [FYSETC](https://github.com/FYSETC/CHAMELEON_X5) and the MDM is based on a Mellow design; see [SOURCES.md](../../Docs/SOURCES.md).

Components in the file. Names in the third column are the names in the STEP file, so you can find a part in your CAD program.

| Component                               | Qty | Name in STEP file                         |
| --------------------------------------- | ---:| ----------------------------------------- |
| &emsp;**Enclosure**                     |     |                                           |
| &emsp;&emsp;Case                        | 1   | `Case`                                    |
| &emsp;&emsp;Main lid                    | 1   | `Main Lid`                                |
| &emsp;&emsp;PSU lid                     | 1   | `PSU Lid`                                 |
| &emsp;**Panels**                        |     |                                           |
| &emsp;&emsp;Frame                       | 1   | `Frame`                                   |
| &emsp;&emsp;Bowden panel                | 1   | `Bowden Panel`                            |
| &emsp;&emsp;Cable panel                 | 1   | `Cable Panel`                             |
| &emsp;&emsp;Strain relief               | 1   | (separate body in `Cable Panel`)          |
| &emsp;&emsp;Bowden plug                 | 14  | (separate bodies in `Bowden Panel`)       |
| &emsp;&emsp;Cable plug                  | 7   | (separate bodies in `Cable Panel`)        |
| &emsp;**Filament motion sensors**       |     |                                           |
| &emsp;&emsp;Assembly cover              | 1   | `FMS Cover`                               |
| &emsp;&emsp;PCB cover                   | 1   | `pcb_cover`                               |
| &emsp;&emsp;Main body                   | 1   | `main_body`                               |
| &emsp;&emsp;Rear cover                  | 1   | `rear_cover`                              |
| &emsp;&emsp;Upper cover                 | 1   | `upper_cover`                             |
| &emsp;&emsp;Switch sensor trigger block | 1   | `switch_sensor_trigger_block`             |
| &emsp;**Electronics**                   |     |                                           |
| &emsp;&emsp;Fan 2510                    | 1   | `Fan 1939K18`                             |
| &emsp;&emsp;Chameleon X5 main board     | 1   | `Chameleon_X5_main_board_with_components` |
| &emsp;&emsp;Chameleon X5 IO board       | 1   | `Chameleon_X5_IO_board_V1B`               |

## STL export

`python3 3D/export_stl.py` writes the parts below the groups Enclosure, Panels and Filament motion sensors of `controller_assembly` to `3D/STL`, named after the Component column and quantity. Only changed files are rewritten. Requirements and options: see the top of the script. The docks are not exported yet.
