#include <Wire.h>
#include <Servo.h>
#include <Adafruit_TCS34725.h>
#include "SorterCore.h"
using namespace sorter;
// UNO pin assignments; active-low beam-break outputs and reset button.
const uint8_t ESTOP=2, INSPECT=3, RED_EXIT=4, BLUE_EXIT=5, PWM=6,
              AIN1=7, AIN2=8, SERVO=9, STBY=10, RESET=11;
const uint8_t MOTOR_DUTY=180; // Initial estimate; calibrate actual loaded belt speed.
Adafruit_TCS34725 color(TCS34725_INTEGRATIONTIME_50MS,TCS34725_GAIN_4X);
Servo gate;
Controller control;
bool colorOK=false;
bool low(uint8_t p){return digitalRead(p)==LOW;}
void setup(){
  pinMode(ESTOP,INPUT_PULLUP); // NC auxiliary contact to GND: HIGH = stop/open wire.
  pinMode(INSPECT,INPUT_PULLUP); pinMode(RED_EXIT,INPUT_PULLUP);
  pinMode(BLUE_EXIT,INPUT_PULLUP); pinMode(RESET,INPUT_PULLUP);
  pinMode(PWM,OUTPUT);pinMode(AIN1,OUTPUT);pinMode(AIN2,OUTPUT);pinMode(STBY,OUTPUT);
  digitalWrite(STBY,LOW);analogWrite(PWM,0);
  digitalWrite(AIN1,HIGH);digitalWrite(AIN2,LOW);
  gate.attach(SERVO);gate.write(15);
  Serial.begin(115200); colorOK=color.begin();
  Inputs startup; startup.eStop=true; control.step(millis(),startup); // Explicit reset required after boot.
  if(!colorOK) Serial.println(F("Color sensor missing: motor disabled."));
}
void loop(){
  Inputs i;
  i.eStop=digitalRead(ESTOP)==HIGH || !colorOK;
  i.inspect=low(INSPECT); i.redExit=low(RED_EXIT); i.blueExit=low(BLUE_EXIT);
  i.reset=low(RESET);
  uint32_t now=millis();
  if(!i.eStop && colorOK && control.outputs(now).sampleColor){
    uint16_t c; color.getRawData(&i.r,&i.g,&i.b,&c); // Library call may block ~50 ms.
    i.colorValid=c>0 && c<65000;
    // Re-read safety and beam inputs after blocking I2C sample.
    i.eStop=digitalRead(ESTOP)==HIGH; i.inspect=low(INSPECT);
    i.redExit=low(RED_EXIT);i.blueExit=low(BLUE_EXIT);i.reset=low(RESET);
  }
  control.step(millis(),i);
  Outputs o=control.outputs(millis());
  if(!o.belt){analogWrite(PWM,0);digitalWrite(STBY,LOW);}
  else{digitalWrite(STBY,HIGH);analogWrite(PWM,MOTOR_DUTY);}
  if(control.state!=State::ESTOP)gate.write(o.servo);
  static State last=State::ESTOP;
  if(last!=control.state){
    Serial.print(F("State="));Serial.print((int)control.state);
    Serial.print(F(" Fault="));Serial.print((int)control.fault);
    Serial.print(F(" Red="));Serial.print(control.redCount);
    Serial.print(F(" Blue="));Serial.println(control.blueCount);last=control.state;
  }
}
