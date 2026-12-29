# SORT-01 engineering sizing

All dimensions, part weights, friction, duty and currents are design assumptions; no physical measurements.

| Parameter | Value |
|---|---:|
| Chassis | 600 x 180 mm |
| Roller radius | 0.020 m |
| Roller center distance | 0.560 m |
| Belt width | 120 mm |
| Target velocity | 0.150 m/s |
| Nominal test part | 40 x 40 x 20 mm, <=0.10 kg |
| Assumed baseline traction load | 5 N |
| Force margin | 2 |

## Conveyor
- Roller angular velocity: omega = v/r = 7.5 rad/s.
- Roller speed: n = 60v/(2*pi*r) = 71.6 rpm. Choose a nominal 100 rpm 12 V gearmotor, calibrate speed under load (PWM 180/255 is an initial estimate only).
- Equivalent belt length (equal rollers, no stretch): L = 2C + 2*pi*r = 1.246 m. Confirm belt thickness, tension, take-up and actual pulley geometry before purchasing.
- Design tangential force F = 2 x 5 = 10 N.
- Output torque T = F*r = 0.20 N m; mechanical power P = F*v = 1.50 W. Prefer a motor rated at >=0.20 N m continuous at target output speed. Check thermal duty and measured current.
- Motor driver assumption: motor draws <=0.6 A typical and <=2.0 A stall. Select driver/current limit, fuse, conductors and DC-rated switch based on actual stall and transient current; TB6612FNG is provisional only.

## Diverter
- Arm length 0.125 m. Gate positions 0 and -55 degrees relative to conveyor axis; software servo commands 15 and 70 degrees (mount orientation must map these to physical angles).
- Conservative simple lateral friction estimate for a 0.10 kg part on an assumed friction coefficient 0.35: F = mu*m*g = 0.343 N.
- Static torque estimate T = F*0.125 = 0.043 N m; x3 margin = 0.129 N m. Select a servo with nominal torque >=0.25 N m at 5 V, but validate stall/working torque, dynamic impact and actual friction.
- Gate dwell 350 ms; target no-load servo speed <=0.25 s/60 degrees. Verify loaded motion and clearances. There is no gate-position feedback.

## Timing
- Inspection beam x=200 mm; pivot x=410 mm; red beam x=565 mm; side chute beam y=-102 mm.
- Belt nominal travel from inspection center to red beam: 365 / 150 = 2.43 s. Actual synthetic part triggers when its edge reaches a beam.
- Settle = 120 ms; gate dwell = 350 ms; transfer watchdog = 4 s; exit-clear watchdog = 900 ms.
- Test runner measured 4.24 s and 4.32 s virtual load-to-confirmation at nominal speed for red/blue. These are discrete simulation outputs, not physical throughput.

## Power budget (preliminary)
Assume 2.0 A motor stall and 2.0 A servo peak at 5 V. At 85% buck efficiency, servo peak 12 V input = (5*2)/(12*0.85) = 0.98 A. Combined preliminary peak = 2.98 A excluding logic (separate USB supply). Proposed 12 V / 5 A regulated source and 5 V / 3 A buck; check current limits, thermal performance, servo inrush and correct switching. Separate logic and actuator rails with common reference; no mains wiring in scope.
