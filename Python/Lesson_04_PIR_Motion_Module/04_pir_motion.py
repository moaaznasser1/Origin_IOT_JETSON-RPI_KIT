import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

PIR_PIN = 15

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(PIR_PIN, GPIO.IN)

print('Running on:', GPIO.__name__)
print('PIR Motion Sensor ready (Press Ctrl+C to stop)...')

last_state = None

try:
    while True:
        state = GPIO.input(PIR_PIN)
        if state != last_state:
            if state == GPIO.HIGH:
                print('Motion Detected: 1')
            else:
                print('No Motion: 0')
            last_state = state
        time.sleep(0.1)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
