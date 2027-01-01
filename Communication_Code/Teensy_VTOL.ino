#include <string>
#include <Servo.h>
#include <Arduino.h>

class Motor {
private:
    int pin;
    Servo esc;
    const int minPWM = 1000;
    const int maxPWM = 2000;
    int currentPWM;


public:
    Motor(int p) {
        pin = p;
        currentPWM = minPWM
    }

    void begin() {
        esc.attach(pin, minPWM, maxPWM);
        setPWM(minPWM);
    }

    void setPWM(int pwm) {
        currentPWM = constrain(pwm, minPWM, maxPWM);
        esc.writeMicroseconds(currentPWM);
    }

    int getPWM() {
        return currentPWM;
    }
};

class SerialMessage {
private:
public:
};

void setup() {

}

void loop() {

}