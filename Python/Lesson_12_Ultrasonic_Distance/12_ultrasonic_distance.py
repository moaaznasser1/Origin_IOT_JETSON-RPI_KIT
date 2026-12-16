import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

TRIG_PIN = 16
ECHO_PIN = 18

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(TRIG_PIN, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(ECHO_PIN, GPIO.IN)

def get_distance():
    GPIO.output(TRIG_PIN, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(TRIG_PIN, GPIO.LOW)
    pulse_start = time.time()
    timeout = pulse_start + 0.05
    while GPIO.input(ECHO_PIN) == 0:
        pulse_start = time.time()
        if pulse_start >= timeout:
            return None
    pulse_end = time.time()
    timeout = pulse_end + 0.05
    while GPIO.input(ECHO_PIN) == 1:
        pulse_end = time.time()
        if pulse_end >= timeout:
            return None
    duration = pulse_end - pulse_start
    return round(duration * 17150, 2)

print('Running on:', GPIO.__name__)
print('Ultrasonic Distance Sensor test started (Press Ctrl+C to stop)...')

try:
    while True:
        dist = get_distance()
        if dist is not None:
            print('Distance (cm):', dist)
        else:
            print('Out of range')
        time.sleep(0.5)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
