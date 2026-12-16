import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

SEGMENTS = [7, 11, 13, 15, 16, 18, 22]
DIGITS = [29, 31, 35, 37]

DIGITS_MAP = {
    '0': (1, 1, 1, 1, 1, 1, 0),
    '1': (0, 1, 1, 0, 0, 0, 0),
    '2': (1, 1, 0, 1, 1, 0, 1),
    '3': (1, 1, 1, 1, 0, 0, 1),
    '4': (0, 1, 1, 0, 0, 1, 1),
    '5': (1, 0, 1, 1, 0, 1, 1),
    '6': (1, 0, 1, 1, 1, 1, 1),
    '7': (1, 1, 1, 0, 0, 0, 0),
    '8': (1, 1, 1, 1, 1, 1, 1),
    '9': (1, 1, 1, 1, 0, 1, 1)
}

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
for pin in SEGMENTS:
    GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)
for pin in DIGITS:
    GPIO.setup(pin, GPIO.OUT, initial=GPIO.HIGH)

def display_number(num_str):
    for idx, ch in enumerate(num_str.zfill(4)):
        pattern = DIGITS_MAP.get(ch, (0, 0, 0, 0, 0, 0, 0))
        for seg_pin, val in zip(SEGMENTS, pattern):
            GPIO.output(seg_pin, val)
        GPIO.output(DIGITS[idx], GPIO.LOW)
        time.sleep(0.002)
        GPIO.output(DIGITS[idx], GPIO.HIGH)

print('Running on:', GPIO.__name__)
print('4-Digit 7-Segment test started (Press Ctrl+C to stop)...')

counter = 0
last_tick = time.time()

try:
    while True:
        display_number(str(counter))
        if time.time() - last_tick >= 0.5:
            counter = (counter + 1) % 10000
            last_tick = time.time()
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
