import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

SERVO_PIN = 33

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(SERVO_PIN, GPIO.OUT)

pwm = GPIO.PWM(SERVO_PIN, 50)

def set_angle(angle):
    duty = 2.5 + (angle / 18.0)
    pwm.ChangeDutyCycle(duty)

print('Running on:', GPIO.__name__)
print('Servo Motor test started (Press Ctrl+C to stop)...')

try:
    pwm.start(0)
    while True:
        for angle in (0, 90, 180, 90):
            set_angle(angle)
            print('Servo Angle:', angle)
            time.sleep(1)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    pwm.stop()
    GPIO.cleanup()
