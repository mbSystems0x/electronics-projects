#include <Arduino.h>
#include <ezButton.h>


#define VRX_PIN A1
#define VRY_PIN A0
#define SW_PIN 2

ezButton button(SW_PIN);

int xValue = 0;
int yValue = 0;
int bValue = 0;


void setup() {
  Serial.begin(9600);
  button.setDebounceTime(50);
}

void loop() {
  button.loop();
  xValue = analogRead(VRX_PIN);
  yValue = analogRead(VRY_PIN);
  bValue = button.getState();

  Serial.print(xValue);
  Serial.print(",");
  Serial.print(yValue);
  Serial.print(",");
  Serial.println(bValue);
  delay(50);
}

