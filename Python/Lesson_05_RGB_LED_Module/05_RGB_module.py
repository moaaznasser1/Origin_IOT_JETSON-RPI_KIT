import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

RED_PIN = 11
GREEN_PIN = 13
BLUE_PIN = 15

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
for pin in (RED_PIN, GREEN_PIN, BLUE_PIN):
    GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)

colors = [('Red', 1, 0, 0), ('Green', 0, 1, 0), ('Blue', 0, 0, 1), ('Yellow', 1, 1, 0), ('Cyan', 0, 1, 1), ('Magenta', 1, 0, 1), ('White', 1, 1, 1), ('Off', 0, 0, 0)]

print('Running on:', GPIO.__name__)
print('RGB LED test started (Press Ctrl+C to stop)...')

try:
    while True:
        for name, r, g, b in colors:
            GPIO.output(RED_PIN, r)
            GPIO.output(GREEN_PIN, g)
            GPIO.output(BLUE_PIN, b)
            print('Color:', name)
            time.sleep(0.7)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
