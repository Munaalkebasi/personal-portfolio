// SORT-01  |  conceptual parametric assembly; dimensions in mm
// Set gate_angle to 0 for straight red route or -55 for blue diversion.
$fn=48;
L=600; W=180; belt_w=120; roller_r=20; roller_z=80;
gate_angle=-55;
module block(pos,dim,c){ color(c) translate(pos) cube(dim); }
module roller(x){
 color("#A7B3BD") translate([x,-65,roller_z]) rotate([-90,0,0]) cylinder(h=130,r=roller_r);
 color("#65727D") translate([x,-85,roller_z]) rotate([-90,0,0]) cylinder(h=170,r=5);
}
module chute(){
 // Conceptual side chute: horizontal entry lip and sloped tray, no detailed fabrication.
 color("#C2D1DB") translate([485,-60,99]) rotate([15,0,0]) translate([0,-105,-3]) cube([95,105,3]);
 color("#8295A4") translate([485,-162,65]) cube([95,3,23]);
 color("#8295A4") translate([485,-162,65]) cube([3,102,23]);
 color("#8295A4") translate([577,-162,65]) cube([3,102,23]);
}
module beam(x,y=0){
 color("#5CCAB1") translate([x-5,y-70,100]) cube([10,10,24]);
 color("#5CCAB1") translate([x-5,y+60,100]) cube([10,10,24]);
}
module conveyor(){
 // Base rails and crossmembers, frame feet
 for(y=[-85,70]){
  block([0,y,0],[L,15,18],"#273C4E");
  block([0,y,55],[L,15,12],"#536B7D");
  for(x=[10,290,570])block([x,y,18],[20,15,37],"#536B7D");
 }
 for(x=[0,290,580])block([x,-85,0],[20,170,18],"#273C4E");
 for(x=[15,575])roller(x==15?20:580);
 // Continuous belt top and return, shown simplified as straight runs and roller cylinders.
 block([20,-60,98],[560,belt_w,2],"#293640");
 block([20,-60,60],[560,belt_w,2],"#293640");
 // Slider bed below top run to support parts
 block([30,-60,94],[530,120,4],"#889AA7");
 // guide rails, side opening on blue route
 block([35,60,101],[540,5,13],"#B3C0C8");
 block([35,-65,101],[440,5,13],"#B3C0C8");
 block([580,-65,101],[15,5,13],"#B3C0C8");
 // motor envelope, shaft and mount near drive roller
 block([565,85,64],[32,53,32],"#B4BCC1");
 block([545,70,55],[50,20,8],"#748696");
 // inspection gantry and color sensor
 for(y=[-76,66])block([190,y,100],[20,10,69],"#436178");
 block([190,-76,159],[20,152,10],"#436178");
 block([192,-14,146],[16,28,13],"#6DD6BA");
 beam(200);
 // servo bracket and arm at gate pivot; pivot center 410,+55
 block([392,63,104],[37,18,12],"#B1BFC9");
 block([397,48,117],[26,22,25],"#3578A0");
 color("#F2B64D") translate([410,55,111]) rotate([0,0,gate_angle]) translate([0,-3,0]) cube([125,6,20]);
 color("#EFCF67") translate([410,55,141]) cylinder(r=6,h=3);
 // outlet beams
 beam(565);
 color("#5CCAB1") translate([485,-102,89]) cube([10,10,20]);
 color("#5CCAB1") translate([570,-102,89]) cube([10,10,20]);
 chute();
 // red discharge tray
 block([600,-60,96],[80,120,3],"#AEBEC9");
 block([675,-60,96],[5,120,22],"#AEBEC9");
 block([600,-65,96],[80,5,22],"#AEBEC9");
 block([600,60,96],[80,5,22],"#AEBEC9");
}
conveyor();
