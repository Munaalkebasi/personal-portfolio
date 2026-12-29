# SORT-01 — Automated Industrial Sorting System

[Open the interactive simulation](https://munaalkebasi.github.io/personal-portfolio/sort-01/)

![Two-route diverter plan](drawings/route-plan.svg)

A simulation-first mechatronics engineering portfolio project for industrial automation. A conveyor presents a single part to an RGB inspection station; a step controller classifies color, moves a servo diverter, then verifies the selected exit before accepting the next part. Unknown colors and faults latch the belt off.

**Status:** conceptual mechanical/electrical design and software verification only. No physical hardware was fabricated or tested.

## Interactive demo

Open [index.html](index.html) in a modern browser (no dependencies, server, or network needed). Feed red/blue/unknown parts, use the auto demo, or inject a jam or wrong exit. The emergency-stop and clear/reset controls demonstrate a latched software state.

## Architecture

| Subsystem | Design |
| --- | --- |
| Mechanical | 600 x 180 mm chassis; 120 mm belt; 40 mm rollers; 125 mm diverter arm |
| Electrical | Arduino Uno, TCS34725 RGB breakout, 3 beam sensors, TB6612FNG, 12 V motor, 5 V servo |
| Control | C++11 finite-state machine; RGB ratios; gate dwell; exit confirmation and watchdog |
| Digital twin | JavaScript kinematic transport model and SVG HMI with synthetic readings |

![Dimensioned layout](drawings/mechanical_layout.svg)
![Electrical interconnection](drawings/electrical_map.svg)

## Reproduce the tests

Requirements: GCC or another C++11 compiler, Node.js 18+, Python 3 (optional page rebuilding), OpenSCAD (optional CAD editing).

    g++ -std=c++11 -Wall -Wextra -pedantic tests/test_controller.cpp -o sorter-test
    ./sorter-test
    node tests/test_twin.js
    python3 simulation/build_page.py

| Software validation | Executed result |
| --- | --- |
| Host C++ controller tests | 14/14 PASS |
| Node.js digital twin tests | 7/7 PASS |
| Red load-to-exit confirmation | 4.24 s simulated |
| Blue load-to-exit confirmation | 4.32 s simulated |

See [controller results](tests/results.csv), [twin results](tests/twin_results.csv), [engineering calculations](docs/calculations.md), [BOM](docs/bom.csv), [validation plan](docs/validation.md) and [engineering report](docs/SORT-01_Engineering_Report.pdf).

## Project structure

- index.html — standalone portfolio and simulation page
- firmware/Sorter/ — Arduino adapter and platform-independent controller
- simulation/ — JavaScript model, UI template, and reproducible page builder
- cad/ — parametric OpenSCAD concept assembly and single diverter-arm STL
- drawings/ — editable SVG technical drawings and visualizations
- tests/ — executable automated cases and CSV results
- docs/ — calculations, BOM, validation plan, engineering report

## Firmware setup (planned)

Install Arduino IDE, Arduino AVR Boards, Adafruit TCS34725 and its dependencies plus Servo. Open firmware/Sorter/Sorter.ino. The host controller has been compiled; the Arduino-specific adapter has not been compiled against the AVR toolchain or tested on a board. Verify component datasheets, current limits, wiring, guards, calibration, and independent actuator cutoff before any physical work. This is a concept design, not a certified safety circuit.

## GitHub Pages

In repository Settings > Pages, choose Deploy from a branch, the main branch and root folder. The self-contained index.html becomes the project page. If the project is placed within an existing published website, link directly to its project subfolder's index.html.

## Limitations

Single item only; fixed-speed kinematic transport; synthetic RGB readings; no actual servo dynamics, collision analysis, current or sensor noise. Results are software-only. Prototype fabrication, verification and optimization remain future work.
