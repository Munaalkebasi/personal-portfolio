// Conceptual 125 mm arm: 6 mm wide blade, 20 mm high, with pivot boss.
// Hole is a 3.2 mm clearance placeholder, not a verified servo horn interface.
$fn=72;
difference(){
 union(){
  translate([0,-3,0]) cube([125,6,20]);
  cylinder(r=9,h=20);
 }
 translate([0,0,-1])cylinder(r=1.6,h=22);
}
