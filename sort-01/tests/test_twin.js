const {Twin,States}=require('../simulation/model.js');
const assert=require('node:assert/strict');
let passed=0,failed=0;
console.log("case,result,cycle_ms");
function run(name,fn){try{const n=fn();console.log(name+",PASS,"+(n??""));passed++;}catch(e){console.log(name+",FAIL,"+e.message);failed++;}}
function advance(t,pred,max=10000){for(let x=0;x<max;x+=20){t.tick(20);if(pred())return;}throw Error("Timeout");}
run("Red digital twin",()=>{let t=new Twin();t.feed("red");advance(t,()=>t.controller.redCount===1);assert.equal(t.controller.blueCount,0);return t.finished[0].cycleMs;});
run("Blue digital twin",()=>{let t=new Twin();t.feed("blue");advance(t,()=>t.controller.blueCount===1);assert.equal(t.controller.redCount,0);return t.finished[0].cycleMs;});
run("Unknown digital twin",()=>{let t=new Twin();t.feed("unknown");advance(t,()=>t.controller.state===States.FAULT);assert.equal(t.controller.fault,"UNKNOWN_COLOR");});
run("Jammed transfer",()=>{let t=new Twin();t.feed("red");t.jam=true;advance(t,()=>t.controller.state===States.FAULT);assert.equal(t.controller.fault,"TRANSFER_TIMEOUT");});
run("Wrong destination",()=>{let t=new Twin();t.feed("blue");t.wrong=true;advance(t,()=>t.controller.state===States.FAULT);assert.equal(t.controller.fault,"WRONG_EXIT");});
run("E-stop latch and reset",()=>{let t=new Twin();t.feed("red");t.tick();t.eStop=true;t.tick();assert.equal(t.controller.state,States.ESTOP);t.eStop=false;t.tick();assert.equal(t.controller.state,States.ESTOP);t.reset();assert.equal(t.controller.state,States.READY);});
run("Sequential two-part cycle",()=>{let t=new Twin();t.feed("red");advance(t,()=>!t.part);t.feed("blue");advance(t,()=>!t.part);assert.equal(t.controller.redCount,1);assert.equal(t.controller.blueCount,1);});
console.error(passed+" passed; "+failed+" failed");process.exitCode=failed?1:0;
