// Matching sketch for arduino_control.py
// Upload this to the Arduino R4 before running the Python script.

const int LED = LED_BUILTIN;
String buf;

void setup() {
  Serial.begin(9600);
  pinMode(LED, OUTPUT);
  Serial.println("ready");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n') {
      buf.trim();
      if (buf == "on") {
        digitalWrite(LED, HIGH);
        Serial.println("LED ON");
      } else if (buf == "off") {
        digitalWrite(LED, LOW);
        Serial.println("LED OFF");
      } else if (buf == "blink") {
        for (int i = 0; i < 5; i++) {
          digitalWrite(LED, HIGH); delay(200);
          digitalWrite(LED, LOW);  delay(200);
        }
        Serial.println("blink done");
      } else {
        Serial.println("unknown");
      }
      buf = "";
    } else {
      buf += c;
    }
  }
}
