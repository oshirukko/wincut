import RPi.GPIO as GPIO
import time

LF = 5
LB = 6
RF = 13
RB = 19

PWM_L = 12
PWM_R = 18

GPIO.setmode(GPIO.BCM)

GPIO.setup(LF, GPIO.OUT)
GPIO.setup(LB, GPIO.OUT)
GPIO.setup(RF, GPIO.OUT)
GPIO.setup(RB, GPIO.OUT)

GPIO.setup(PWM_L, GPIO.OUT)
GPIO.setup(PWM_R, GPIO.OUT)

pwm_l = GPIO.PWM(PWM_L, 1000)
pwm_r = GPIO.PWM(PWM_R, 1000)

pwm_l.start(0)
pwm_r.start(0)


def move(duty:int, dir:str) -> None:
 duty = int(duty)

 if dir == "forward":
     GPIO.output(LF, 1)
     GPIO.output(LB, 0)
     GPIO.output(RF, 1)
     GPIO.output(RB, 0)
     pwm_l.ChangeDutyCycle(duty)
     pwm_r.ChangeDutyCycle(duty)
 elif direction ==  "left":
     GPIO.output(LF, 1)
     GPIO.output(LB, 0)
     GPIO.output(RF, 1)
     GPIO.output(RB, 0)
     pwm_l.ChangeDutyCycle(duty * 0.3)
     pwm_r.ChangeDutyCycle(duty)
 elif direction == "right":
     GPIO.output(LF, 1)
     GPIO.output(LB, 0)
     GPIO.output(RF, 1)
     GPIO.output(RB, 0)
     pwm_l.ChangeDutyCycle(duty)
     pwm_r.ChangeDutyCycle(duty * 0.3)
 else:
     GPIO.output(LF, 0)
     GPIO.output(LB, 0)
     GPIO.output(RF, 0)
     GPIO.output(RB, 0)
     pwm_l.ChangeDutyCycle(0)
     pwm_r.ChangeDutyCycle(0)

if __name__ == "__main__":
    try:
        while True:
            duty, direction = input("duty,dir = ").split(",")
            move(duty, direction)

    except KeyboardInterrupt:
        pass

    finally:
        GPIO.cleanup()
