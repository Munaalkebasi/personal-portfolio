#include "../firmware/Sorter/SorterCore.h"
#include <iostream>
#include <stdexcept>
using namespace sorter;
int pass=0,fail=0;
#define CHECK(x) if(!(x)) throw std::runtime_error(#x)
void test(const char* name, void(*fn)()){
 try{fn();++pass;std::cout<<name<<",PASS\n";}catch(const std::exception& e){++fail;std::cout<<name<<",FAIL: "<<e.what()<<"\n";}
}
void start(Controller& c, Inputs& i, bool blue=false,uint32_t t=100){
 i.inspect=true;c.step(t,i);CHECK(c.state==State::SETTLE);CHECK(!c.outputs(t).belt);
 CHECK(!c.outputs(t+119).sampleColor);CHECK(c.outputs(t+120).sampleColor);
 i.colorValid=true;i.r=blue?100:800;i.g=100;i.b=blue?800:100;c.step(t+120,i);
 CHECK(c.state==State::POSITION_GATE);CHECK(c.outputs(t+120).servo==(blue?70:15));
 c.step(t+469,i);CHECK(!c.outputs(t+469).belt);
 c.step(t+470,i);CHECK(c.state==State::TRANSFER);CHECK(c.outputs(t+470).belt);
 i.inspect=false;i.colorValid=false;
}
int main(){
 std::cout<<"case,result\n";
 test("Nominal red",+[](){Controller c;Inputs i;start(c,i);i.redExit=true;c.step(2300,i);CHECK(c.state==State::CLEAR_EXIT);i.redExit=false;c.step(2450,i);CHECK(c.redCount==1&&c.blueCount==0&&c.state==State::READY);});
 test("Nominal blue",+[](){Controller c;Inputs i;start(c,i,true);i.blueExit=true;c.step(2350,i);i.blueExit=false;c.step(2500,i);CHECK(c.blueCount==1&&c.state==State::READY);});
 test("Ambiguous RGB rejects",+[](){Controller c;Inputs i;i.inspect=true;c.step(100,i);i.colorValid=true;i.r=i.g=i.b=300;c.step(220,i);CHECK(c.fault==Fault::UNKNOWN_COLOR&&c.rejectedCount==1&&!c.outputs(220).belt);});
 test("Dark RGB rejects",+[](){CHECK(classify(20,2,1)==Route::NONE);});
 test("Color sample timeout",+[](){Controller c;Inputs i;i.inspect=true;c.step(100,i);c.step(1100,i);CHECK(c.fault==Fault::UNKNOWN_COLOR);});
 test("Wrong exit",+[](){Controller c;Inputs i;start(c,i);i.blueExit=true;c.step(2000,i);CHECK(c.fault==Fault::WRONG_EXIT&&!c.outputs(2000).belt);});
 test("Transfer timeout",+[](){Controller c;Inputs i;start(c,i);c.step(4569,i);CHECK(c.state==State::TRANSFER);c.step(4570,i);CHECK(c.fault==Fault::TRANSFER_TIMEOUT);});
 test("Blocked exit at startup",+[](){Controller c;Inputs i;i.redExit=true;c.step(0,i);CHECK(c.fault==Fault::BLOCKED_EXIT);});
 test("Exit stuck",+[](){Controller c;Inputs i;start(c,i);i.redExit=true;c.step(1900,i);c.step(2800,i);CHECK(c.fault==Fault::EXIT_STUCK&&c.redCount==0);});
 test("E-stop and release latch",+[](){Controller c;Inputs i;start(c,i);i.eStop=true;c.step(700,i);CHECK(c.state==State::ESTOP&&!c.outputs(700).belt);i.eStop=false;c.step(800,i);CHECK(c.state==State::ESTOP);i.reset=true;c.step(900,i);CHECK(c.state==State::READY);});
 test("Reset with blocked inspection",+[](){Controller c;Inputs i;i.inspect=true;i.eStop=true;c.step(0,i);i.eStop=false;i.reset=true;c.step(10,i);CHECK(c.state==State::ESTOP);i.inspect=false;c.step(20,i);CHECK(c.state==State::ESTOP);i.reset=false;c.step(30,i);i.reset=true;c.step(40,i);CHECK(c.state==State::READY);});
 test("Millis rollover",+[](){Controller c;Inputs i;start(c,i,true,0xffffff80u);CHECK(c.state==State::TRANSFER);});
 test("Both exit sensors active",+[](){Controller c;Inputs i;start(c,i);i.redExit=i.blueExit=true;c.step(1900,i);CHECK(c.fault==Fault::WRONG_EXIT);});
 test("No double count",+[](){Controller c;Inputs i;start(c,i);i.redExit=true;c.step(1900,i);i.redExit=false;c.step(2300,i);c.step(2400,i);CHECK(c.redCount==1);});
 std::cerr<<pass<<" passed; "<<fail<<" failed\n";return fail?1:0;
}
