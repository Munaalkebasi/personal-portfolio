from pathlib import Path
import math
D=Path(__file__).resolve().parent
def start(w,h):
 return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7Z" fill="#506879"/></marker><pattern id="belt" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#344b5b"/><path d="M0 15H16" stroke="#536978" stroke-width="1.5"/></pattern></defs><rect width="100%" height="100%" fill="#f7fafc"/>']
def rect(s,x,y,w,h,fill="#fff",stroke="#344b5b",sw=1,rx=0):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"/>')
def line(s,x,y,X,Y,color="#506879",sw=1.5,dash="",arrow=False):s.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{color}" stroke-width="{sw}" {f"stroke-dasharray={chr(34)+dash+chr(34)}" if dash else ""} {"marker-end="+chr(34)+"url(#arrow)"+chr(34) if arrow else ""}/>')
def txt(s,x,y,t,sz=15,color="#243848",weight=400,anchor="start"):
 t=t.replace("&","&amp;").replace("<","&lt;")
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{sz}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')
def circle(s,x,y,r,fill,stroke="#344b5b"):s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}"/>')
def poly(s,pts,fill,stroke="#344b5b",sw=1):s.append(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
def dimx(s,x,X,y,origin,label):
 line(s,x,origin,x,y+6,"#8496a6",1);line(s,X,origin,X,y+6,"#8496a6",1);line(s,x,y,X,y,"#506879",1);line(s,x-4,y+4,x+4,y-4);line(s,X-4,y+4,X+4,y-4);txt(s,(x+X)/2,y-5,label,13,"#2d5066",700,"middle")
def dimy(s,y,Y,x,origin,label):
 line(s,origin,y,x+5,y,"#8496a6",1);line(s,origin,Y,x+5,Y,"#8496a6",1);line(s,x,y,x,Y,"#506879",1);line(s,x-4,y+4,x+4,y-4);line(s,x-4,Y+4,x+4,Y-4);txt(s,x-8,(y+Y)/2,label,13,"#2d5066",700,"end")
def save(s,name): (D/name).write_text("".join(s)+"</svg>")
s=start(1000,730)
txt(s,34,37,"SORT-01  /  GENERAL ARRANGEMENT",23,weight=700);txt(s,34,60,"Orthographic concept • nominal dimensions in mm • not a released fabrication drawing",13,"#607585")
# x 140 to 740 at unit scale; y 228 maps center, positive y upward
x0=140; yc=230
txt(s,34,95,"TOP VIEW",15,weight=700)
rect(s,140,140,600,180,"#d7e2e8")
rect(s,160,170,560,120,"url(#belt)");rect(s,140,145,600,12,"#8da2b1");rect(s,140,303,600,12,"#8da2b1")
for x in [160,720]:rect(s,x-10,170,20,120,"#9aacb8")
rect(s,175,165,540,5,"#aabcc8");rect(s,175,290,440,5,"#aabcc8")
# discharge
rect(s,740,170,80,120,"#eed1cd","#ac635b");txt(s,780,234,"RED",14,"#8e3b36",700,"middle")
rect(s,625,290,95,105,"#c6deef","#477caa");txt(s,672,346,"BLUE",14,"#346186",700,"middle")
# gantry, sensors
rect(s,330,154,20,152,"none","#41a88f",2);circle(s,340,230,8,"#49bd9e");line(s,340,167,340,293,"#49bd9e",2,"5 4")
circle(s,550,175,7,"#efb54f");line(s,550,175,675,175,"#e9ab47",5,"7 5")
end=(550+125*math.cos(math.radians(55)),175+125*math.sin(math.radians(55)))
line(s,550,175,*end,"#eab14c",7);circle(s,550,175,7,"#eab14c")
line(s,705,170,705,290,"#49bd9e",2,"5 4");line(s,625,332,720,332,"#49bd9e",2,"5 4")
line(s,390,230,475,230,"#c3d2da",2,arrow=True);txt(s,431,219,"FLOW",11,"#dce8ef",700,"middle")
dimx(s,140,740,116,140,"600 chassis");dimy(s,140,320,113,140,"180");dimy(s,170,290,890,820,"120")
# station coords dimension baseline below view
for x in [140,340,550,705]:line(s,x,320 if x<625 else 290,x,431,"#a3b4bf",0.8,"3 4")
dimx(s,140,340,421,320,"200 inspect");dimx(s,340,550,421,320,"210 to pivot");dimx(s,550,705,421,320,"155 to red exit")
txt(s,340,325,"RGB + beam",12,"#1e7a66",700,"middle");txt(s,552,156,"Servo pivot",12,"#855d16",700,"middle");txt(s,704,162,"Red beam",11,"#1e7a66",700,"middle")
txt(s,728,363,"Blue beam",11,"#1e7a66",700);line(s,725,355,707,335,"#1e7a66",1)
# side view scale .85 (vertical at actual 1px/mm); 600*0.85=510
txt(s,34,468,"SIDE VIEW",15,weight=700)
X=140; Z=655
def xx(v):return X+v
def zz(v):return Z-v
rect(s,xx(0),zz(18),600,18,"#536b7d");rect(s,xx(0),zz(67),600,12,"#8da2b1")
for x in [10,290,570]:rect(s,xx(x),zz(55),20,37,"#8da2b1")
for x in [20,580]:circle(s,xx(x),zz(80),20,"#a0b3c1")
rect(s,xx(20),zz(100),560,3,"#344b5b");rect(s,xx(20),zz(62),560,3,"#344b5b")
rect(s,xx(190),zz(169),20,69,"#436178");rect(s,xx(190),zz(159),20,13,"#49bd9e")
rect(s,xx(397),zz(142),26,25,"#3578a0");rect(s,xx(410),zz(131),125,20,"#efb54f")
rect(s,xx(565),zz(96),32,32,"#abb9c3")
dimy(s,zz(0),zz(100),109,140,"100");dimy(s,zz(169),zz(0),89,140,"169")
line(s,xx(580),zz(80),790,530,"#506879",1,arrow=True);txt(s,794,533,"Ø40 roller",13,weight=700)
txt(s,31,705,"DWG M-01  |  REV A",13,weight=700);txt(s,969,705,"Units: mm  •  schematic scale 1 px/mm",12,"#607585",anchor="end")
save(s,"mechanical_layout.svg")
# Isometric, projection x along right-down, y right-up (front = -y), z up
s=start(1100,650);txt(s,42,43,"SORT-01  /  CONCEPT ASSEMBLY",25,weight=700);txt(s,42,68,"Isometric engineering illustration • simplified motor, electronics and chute envelopes",13,"#607585")
def P(p):
 x,y,z=p;return (155+1.04*x+0.60*y,250+0.30*x-0.45*y-1.05*z)
def box3(x,y,z,dx,dy,dz,col,side,front,stroke="#304655"):
 a=(x,y,z);b=(x+dx,y,z);c=(x+dx,y+dy,z);d=(x,y+dy,z)
 A=(x,y,z+dz);B=(x+dx,y,z+dz);C=(x+dx,y+dy,z+dz);E=(x,y+dy,z+dz)
 for pts,fill in [([a,b,B,A],front),([b,c,C,B],side),([A,B,C,E],col)]:poly(s,[P(p) for p in pts],fill,stroke,.9)
# frame legs and back rails then belt
for x in [10,290,570]:
 box3(x,70,10,20,15,45,"#8399ac","#52687a","#637b8d")
box3(0,70,0,600,15,18,"#536b7d","#2d4050","#3e5364")
box3(0,70,55,600,15,12,"#9eb0bd","#657d90","#7892a5")
for x in [0,290,580]:box3(x,-85,0,20,170,18,"#738b9b","#4b6173","#526a7a")
for x in [10,290,570]:box3(x,-85,18,20,15,37,"#8399ac","#52687a","#637b8d")
box3(0,-85,0,600,15,18,"#536b7d","#2d4050","#3e5364")
box3(0,-85,55,600,15,12,"#9eb0bd","#657d90","#7892a5")
box3(20,-60,60,560,120,3,"#445d6b","#293d48","#2e424e")
box3(20,-60,94,560,120,6,"#3b5261","#263947","#293d48")
# parallel belt ribs (top)
for x in range(35,580,18):
 x1,y1=P((x,-60,100));x2,y2=P((x,60,100));line(s,x1,y1,x2,y2,"#526978",1)
box3(35,60,101,540,5,13,"#cad7df","#8297a5","#a1b4c1")
box3(35,-65,101,440,5,13,"#cad7df","#8297a5","#a1b4c1")
box3(580,-65,101,15,5,13,"#cad7df","#8297a5","#a1b4c1")
box3(565,85,64,32,53,32,"#b7c3cc","#8297a5","#9aaab5")
# chutes
poly(s,[P(v) for v in [(485,-60,99),(580,-60,99),(580,-165,72),(485,-165,72)]],"#a7cce7","#5a83a0")
poly(s,[P(v) for v in [(485,-165,72),(580,-165,72),(580,-165,91),(485,-165,91)]],"#79a7c6","#5a83a0")
box3(600,-60,96,80,120,3,"#e1a6a1","#986b66","#bd8b84")
box3(675,-60,99,5,120,20,"#edb7ae","#a36e68","#bc857e")
# red / blue parts 
box3(125,-20,101,40,40,22,"#f29289","#b94340","#db635b")
box3(345,-20,101,40,40,22,"#83baf3","#3b6daa","#598bd1")
# inspection gantry
box3(190,66,100,20,10,69,"#7794ab","#31485b","#4d6f88")
box3(190,-76,100,20,10,69,"#7794ab","#31485b","#4d6f88")
box3(190,-76,159,20,152,10,"#86a0b5","#45637b","#62849d")
box3(192,-14,146,16,28,13,"#7cdbbf","#389f83","#54bf9e")
# servo and angled diverter
box3(397,48,117,26,22,25,"#639fcb","#265b83","#387cad")
pivot=(410,55)
ex=410+125*math.cos(math.radians(55));ey=55-125*math.sin(math.radians(55))
poly(s,[P(v) for v in [(410,55,111),(ex,ey,111),(ex,ey,131),(410,55,131)]],"#efb54f","#9e6d24",1.5)
for x,y in [(200,-70),(200,60),(565,-70),(565,60),(485,-102),(570,-102)]:box3(x-5,y,100 if y> -90 else 89,10,10,20,"#89e3c9","#2b8c73","#49b89b")
# callouts
for label,pos,target in [("01  COLOR INSPECTION",(66,108),(200,0,165)),("02  SERVO DIVERTER",(660,100),(410,55,136)),("03  12 V DRIVE",(887,166),(580,110,90)),("04  BLUE CHUTE",(770,532),(530,-135,82)),("05  RED TRAY",(900,424),(650,0,100)),("06  FRAME",(110,510),(110,-85,38))]:
 x,y=pos;tx,ty=P(target);line(s,x+10,y+10,tx,ty,"#7991a2",1.5);circle(s,tx,ty,3,"#f7fafc","#54768b");txt(s,x,y,label,14,weight=700)
txt(s,42,613,"600 × 180 mm chassis   |   120 mm belt   |   Ø40 mm roller   |   125 mm diverter arm",15,"#607585")
save(s,"isometric_assembly.svg")
# Electrical sheet: power row and signal point-to-point pin map. Ground explicit.
s=start(1050,800);txt(s,34,39,"SORT-01  /  ELECTRICAL INTERCONNECTION",24,weight=700);txt(s,34,65,"Low-voltage concept • interconnect map, not a safety-certified circuit",13,"#607585")
def block(x,y,w,h,title,lines,fill="#fff"):
 rect(s,x,y,w,h,fill,"#8fa8b7",1.5,10);txt(s,x+12,y+24,title,16,weight=700)
 for j,t in enumerate(lines):txt(s,x+12,y+46+j*19,t,12,"#385364")
block(32,100,180,93,"12 V DC, 5 A",["Fuse near source","Common DC return"],"#f0f5f7")
block(258,100,220,93,"E-stop power contact",["NC, DC-rated contactor","Cuts actuator supply"],"#fff1e3")
block(525,100,205,93,"TB6612FNG",["VM: switched 12 V","VCC: regulated logic"],"#e5f2ef")
block(785,100,230,93,"Gearmotor",["A01 / A02","12 V nominal, 100 rpm"],"#e5f2ef")
for a,b in [(212,258),(478,525),(730,785)]:line(s,a,142,b-5,142,"#d07837",3,arrow=True)
block(258,236,220,100,"5 V actuator buck",["Input: switched 12 V","Output: 5 V / 3 A"],"#fff1e3")
block(525,236,205,100,"Servo",["5 V switched + GND","Signal: UNO D9"],"#fff1e3")
line(s,500,142,500,215,"#d07837",2);line(s,500,215,367,215,"#d07837",2);line(s,367,215,367,236,"#d07837",2,arrow=True);line(s,478,286,520,286,"#d07837",2,arrow=True)
block(32,236,180,100,"5 V logic source",["USB supply to UNO","Separate from servo rail"],"#e5eef7")
block(785,236,230,100,"Common GND",["Source −, UNO GND,","driver, sensors, servo"],"#e5eef7")
txt(s,34,377,"SIGNALS / UNO PIN MAP",17,weight=700)
# controller as center, wire labels
block(398,408,252,302,"Arduino UNO",["D2   E-stop sense (NC)","D3   Inspection beam","D4   Red exit beam","D5   Blue exit beam","D6   Motor PWM","D7 / D8   AIN1 / AIN2","D9   Servo signal","D10  Driver STBY","D11  Reset (NO)","A4 / A5  SDA / SCL","5 V / GND  Logic only"],"#e5eef7")
block(34,408,300,91,"E-stop aux + reset",["D2 NC to GND: open = stop","D11 NO to GND: press = reset"],"#fff1e3")
block(34,520,300,91,"3 × beam-break sensors",["D3 / D4 / D5: active-low outputs","5 V-compatible outputs + GND"],"#e5f2ef")
block(34,632,300,78,"RGB sensor breakout",["TCS34725: A4 SDA, A5 SCL","5 V-compatible breakout only"],"#e5f2ef")
for y in [453,565,670]:line(s,334,y,393,y,"#399a85",2,arrow=True)
block(715,408,300,113,"TB6612FNG logic",["D6 PWMA  ·  D7 AIN1","D8 AIN2  ·  D10 STBY","VCC 5 V, GND common"],"#e5f2ef")
line(s,650,464,710,464,"#399a85",2,arrow=True)
block(715,550,300,91,"Servo control",["D9 PWM pulse train","Power via actuator buck only"],"#fff1e3")
line(s,650,597,710,597,"#399a85",2,arrow=True)
txt(s,34,752,"DWG E-01  |  REV A",13,weight=700);txt(s,34,774,"Select fuse, wire, contactor and driver after measuring stall current; guard the conveyor before energizing.",12,"#607585")
save(s,"electrical_map.svg")
