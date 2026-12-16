import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

RELAY_PIN = 11

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(RELAY_PIN, GPIO.OUT, initial=GPIO.LOW)

print('Running on:', GPIO.__name__)
print('Relay test started (Press Ctrl+C to stop)...')

try:
    while True:
        GPIO.output(RELAY_PIN, GPIO.HIGH)
        print('Relay State: HIGH')
        time.sleep(1)
        GPIO.output(RELAY_PIN, GPIO.LOW)
        print('Relay State: LOW')
        time.sleep(1)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
