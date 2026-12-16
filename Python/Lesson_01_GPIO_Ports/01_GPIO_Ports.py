import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

LED_PINS = [29, 31, 33, 35]
BUTTON_PIN = 37

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
for pin in LED_PINS:
    GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(BUTTON_PIN, GPIO.IN)

print('Running on:', GPIO.__name__)
print('PORT A test started (Press Ctrl+C to stop)...')

try:
    while True:
        btn_state = GPIO.input(BUTTON_PIN)
        for pin in LED_PINS:
            GPIO.output(pin, GPIO.HIGH)
            time.sleep(0.15)
            GPIO.output(pin, GPIO.LOW)
        if btn_state == GPIO.LOW:
            print('Button Pressed: 0')
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
