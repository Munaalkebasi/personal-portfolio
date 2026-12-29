// Offline digital twin. Controller state logic mirrors firmware/Sorter/SorterCore.h.
// Physical transport is a deliberately simplified kinematic model, not a dynamics solver.
const States={READY:"READY",SETTLE:"SETTLE",POSITION_GATE:"POSITION_GATE",TRANSFER:"TRANSFER",CLEAR_EXIT:"CLEAR_EXIT",FAULT:"FAULT",ESTOP:"ESTOP"};
const RGB={red:[800,100,100],blue:[100,100,800],unknown:[300,300,300]};
function classify(r,g,b){
 const s=r+g+b;
 if(s<120)return null;
 if(100*r>=55*s&&10*r>=13*g&&10*r>=13*b)return "red";
 if(100*b>=55*s&&10*b>=13*g&&10*b>=13*r)return "blue";
 return null;
}
class Controller{
 constructor(){this.state=States.READY;this.route=null;this.fault=null;this.entered=0;this.redCount=0;this.blueCount=0;this.rejectedCount=0;this.lastReset=false;}
 step(now,i){
  const resetEdge=i.reset&&!this.lastReset;this.lastReset=!!i.reset;
  if(i.eStop){this.state=States.ESTOP;this.fault="ESTOP";this.route=null;return;}
  if([States.ESTOP,States.FAULT].includes(this.state)){
   if(resetEdge&&!i.inspect&&!i.redExit&&!i.blueExit){this.state=States.READY;this.fault=null;this.route=null;this.entered=now;}return;
  }
  const elapsed=now-this.entered, expected=this.route==="red"?i.redExit:i.blueExit, wrong=this.route==="red"?i.blueExit:i.redExit;
  const fail=f=>{this.state=States.FAULT;this.fault=f;};
  switch(this.state){
   case States.READY:
    if(i.redExit||i.blueExit)fail("BLOCKED_EXIT");
    else if(i.inspect){this.state=States.SETTLE;this.route=null;this.entered=now;}break;
   case States.SETTLE:
    if(i.redExit||i.blueExit){fail("BLOCKED_EXIT");break;}
    if(elapsed>=120&&i.colorValid){this.route=i.inspect?classify(...i.rgb):null;
     if(!this.route){this.rejectedCount++;fail("UNKNOWN_COLOR");}
     else{this.state=States.POSITION_GATE;this.entered=now;}
    } else if(elapsed>=1000){this.rejectedCount++;fail("UNKNOWN_COLOR");} break;
   case States.POSITION_GATE:
    if(i.redExit||i.blueExit)fail("BLOCKED_EXIT");
    else if(elapsed>=350){this.state=States.TRANSFER;this.entered=now;}break;
   case States.TRANSFER:
    if(wrong)fail("WRONG_EXIT");
    else if(expected){this.state=States.CLEAR_EXIT;this.entered=now;}
    else if(elapsed>=4000)fail("TRANSFER_TIMEOUT");break;
   case States.CLEAR_EXIT:
    if(wrong)fail("WRONG_EXIT");
    else if(!expected&&!i.inspect){this[this.route+"Count"]++;this.route=null;this.state=States.READY;this.entered=now;}
    else if(elapsed>=900)fail("EXIT_STUCK");break;
  }
 }
 outputs(now){return {belt:[States.READY,States.TRANSFER,States.CLEAR_EXIT].includes(this.state),servo:this.route==="blue"?70:15,sampleColor:this.state===States.SETTLE&&now-this.entered>=120};}
}
class Twin{
 constructor(){this.controller=new Controller();this.now=0;this.part=null;this.eStop=false;this.jam=false;this.wrong=false;this.speed=150;this.logs=[];this.finished=[];this.lastInput={};}
 feed(color){if(!RGB[color]||this.part||this.controller.state!==States.READY)return false;this.part={color,x:24,y:0,travel:0,route:null,born:this.now};this.log("Loaded "+color+" part");return true;}
 log(message){this.logs.unshift({t:this.now,message});this.logs=this.logs.slice(0,30);}
 reset(){this.part=null;this.eStop=false;this.jam=false;this.wrong=false;this.controller.step(this.now,{reset:true});this.controller.step(this.now,{reset:false});this.log("Cleared virtual part; reset acknowledged");}
 tick(dt=20){
  this.now+=dt;const c=this.controller,o=c.outputs(this.now),p=this.part;
  if(p&&o.belt&&!this.eStop&&!(this.jam&&[States.TRANSFER,States.CLEAR_EXIT].includes(c.state))){
   let d=this.speed*dt/1000;
   if(!p.route&&c.route)p.route=this.wrong?(c.route==="red"?"blue":"red"):c.route;
   if(p.route==="blue"&&p.x>=410){p.travel+=d;
    p.x=410+Math.min(p.travel*.76,120);
    p.y=-Math.min(p.travel*.65,155);
   }else p.x+=d;
  }
  const i={inspect:!!p&&Math.abs(p.x-200)<=20&&Math.abs(p.y)<20,
    redExit:!!p&&Math.abs(p.x-565)<=20&&Math.abs(p.y)<20,
    blueExit:!!p&&p.x>=485&&Math.abs(p.y+102)<=20,
    eStop:this.eStop,reset:false,colorValid:!!p&&o.sampleColor,rgb:p?RGB[p.color]:[0,0,0]};
  this.lastInput=i;const old=c.state,total=c.redCount+c.blueCount;
  c.step(this.now,i);
  if(old!==c.state)this.log(c.state+(c.fault?" · "+c.fault:c.route?" · "+c.route.toUpperCase():""));
  if(c.redCount+c.blueCount>total&&p){this.finished.push({route:p.route,cycleMs:this.now-p.born});this.log("Confirmed "+p.route+" bin");}
  if(p&&((p.route==="blue"&&p.y<-150)||(p.route==="red"&&p.x>650))&&c.state===States.READY)this.part=null;
 }
}
if(typeof module!=="undefined")module.exports={Controller,Twin,classify,States};
