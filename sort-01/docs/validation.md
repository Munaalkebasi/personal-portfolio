# Verification and acceptance plan

## Executed
- GCC host tests: g++ -std=c++11 -Wall -Wextra -pedantic tests/test_controller.cpp -o sorter-test && ./sorter-test; 14/14 pass.
- Node.js digital twin: node tests/test_twin.js; 7/7 pass. Synthetic RGB, nominal 150 mm/s, 20 ms integration intervals.
- OpenSCAD conceptual arm exported as simple solid STL. Assembly is editable conceptual geometry, not a tolerance-controlled manufacturable assembly.

## Not executed
Arduino toolchain compilation/upload, physical sensor calibration, stall tests, real servo motion, belt traction, interference analysis, thermal tests, guarding, electrical safety, throughput measurement and hardware repeatability. No hardware prototype was fabricated.

## Proposed hardware tests (after qualified safety review/guarding)
1. Verify disconnected power, correct polarity, fuse, wire and component load ratings before energizing; confirm actuator supply cuts independently of software.
2. Run unloaded and loaded belt speed checks at multiple PWM values. Acceptance: 150 mm/s +/-10% under the intended load.
3. Collect RGB readings for at least 30 known red, blue and unknown objects in controlled lighting. Refit thresholds on calibration set; evaluate held-out parts.
4. Measure servo sweep and dwell with representative objects. Acceptance: no rail interference and route settles before belt resumes.
5. Execute 50 red and 50 blue individually, record actual confusion matrix, pass count, cycle time and failures. Target >=95% correct route in this controlled experiment, not a measured result.
6. With appropriately guarded hardware and supervision, validate exit timeout, blocked sensors, stop and reset. Confirm no unintended restart after a stop or power cycle.
7. Review jam, pinch, light variation, sensor disconnect, gate binding, hot motor and part-spacing risks. Repeat after any correction.

Not safety-rated. A physical system needs appropriate safeguarding, validated safety architecture and risk assessment; simulation logic alone is not a safety system.
