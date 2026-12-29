#pragma once
#include <stdint.h>

// Platform-independent finite-state machine. All timing is in milliseconds.
namespace sorter {
enum class State : uint8_t { READY, SETTLE, POSITION_GATE, TRANSFER, CLEAR_EXIT, FAULT, ESTOP };
enum class Route : uint8_t { NONE, RED, BLUE };
enum class Fault : uint8_t { NONE, UNKNOWN_COLOR, BLOCKED_EXIT, WRONG_EXIT, TRANSFER_TIMEOUT, EXIT_STUCK, ESTOP };
struct Inputs {
  bool inspect=false, redExit=false, blueExit=false, eStop=false, reset=false;
  bool colorValid=false;
  uint16_t r=0, g=0, b=0;
};
struct Outputs { bool belt=false; uint8_t servo=15; bool sampleColor=false; };
inline Route classify(uint16_t r,uint16_t g,uint16_t b) {
  uint32_t sum=(uint32_t)r+g+b;
  if(sum<120) return Route::NONE;
  if(100UL*r>=55UL*sum && 10UL*r>=13UL*g && 10UL*r>=13UL*b) return Route::RED;
  if(100UL*b>=55UL*sum && 10UL*b>=13UL*g && 10UL*b>=13UL*r) return Route::BLUE;
  return Route::NONE;
}
class Controller {
 public:
  static constexpr uint32_t settleMs=120, gateMs=350, transferMs=4000, clearMs=900;
  State state=State::READY;
  Route route=Route::NONE;
  Fault fault=Fault::NONE;
  uint32_t redCount=0,blueCount=0, rejectedCount=0;
  void step(uint32_t now, const Inputs& in) {
    bool resetEdge=in.reset && !lastReset;
    lastReset=in.reset;
    if(in.eStop){ state=State::ESTOP; fault=Fault::ESTOP; route=Route::NONE; return; }
    if(state==State::ESTOP || state==State::FAULT) {
      if(resetEdge && !in.inspect && !in.redExit && !in.blueExit) {
        state=State::READY; fault=Fault::NONE; route=Route::NONE; entered=now;
      }
      return;
    }
    switch(state){
      case State::READY:
        if(in.redExit||in.blueExit){ fail(Fault::BLOCKED_EXIT); break; }
        if(in.inspect) { state=State::SETTLE; entered=now; route=Route::NONE; }
        break;
      case State::SETTLE:
        if(in.redExit||in.blueExit){ fail(Fault::BLOCKED_EXIT); break; }
        if(now-entered>=settleMs && in.colorValid){
          if(!in.inspect || (route=classify(in.r,in.g,in.b))==Route::NONE) {
            ++rejectedCount; fail(Fault::UNKNOWN_COLOR);
          } else {state=State::POSITION_GATE; entered=now;}
        } else if(now-entered>=1000) { ++rejectedCount; fail(Fault::UNKNOWN_COLOR); }
        break;
      case State::POSITION_GATE:
        if(in.redExit||in.blueExit){ fail(Fault::BLOCKED_EXIT); break; }
        if(now-entered>=gateMs){state=State::TRANSFER;entered=now;}
        break;
      case State::TRANSFER:
        if(wrong(in)) {fail(Fault::WRONG_EXIT);break;}
        if(expected(in)){state=State::CLEAR_EXIT;entered=now;break;}
        if(now-entered>=transferMs) fail(Fault::TRANSFER_TIMEOUT);
        break;
      case State::CLEAR_EXIT:
        if(wrong(in)){fail(Fault::WRONG_EXIT);break;}
        if(!expected(in) && !in.inspect){
          if(route==Route::RED)++redCount; else ++blueCount;
          state=State::READY;route=Route::NONE;entered=now;
        } else if(now-entered>=clearMs)fail(Fault::EXIT_STUCK);
        break;
      default: break;
    }
  }
  Outputs outputs(uint32_t now) const {
    Outputs o;
    o.belt=state==State::READY||state==State::TRANSFER||state==State::CLEAR_EXIT;
    o.servo=route==Route::BLUE?70:15;
    o.sampleColor=state==State::SETTLE && now-entered>=settleMs;
    return o;
  }
 private:
  uint32_t entered=0;
  bool lastReset=false;
  bool expected(const Inputs& i) const {return route==Route::RED?i.redExit:i.blueExit;}
  bool wrong(const Inputs& i) const {return route==Route::RED?i.blueExit:i.redExit;}
  void fail(Fault f){state=State::FAULT;fault=f;}
};
} // namespace sorter
