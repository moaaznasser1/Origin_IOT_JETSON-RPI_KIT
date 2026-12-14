import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

TOUCH_PIN = 13

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(TOUCH_PIN, GPIO.IN)

print("Running on:", GPIO.__name__)
print("Touch the sensor to test (Press Ctrl+C to stop)...")

last_state = None

try:
    while True:
        state = GPIO.input(TOUCH_PIN)
        if state != last_state:
            if state == GPIO.HIGH:
                print("Touch Detected! -> 1")
            else:
                print("Released -> 0")
            last_state = state
        time.sleep(0.05)
except KeyboardInterrupt:
    print("\nStopped.")
finally:
    GPIO.cleanup()
