import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

SENSORS = {'LDR': 29, 'Sound': 31, 'Flame': 35, 'Magnetic': 36, 'Gas_MQ': 37, 'Vibration': 38}

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
for pin in SENSORS.values():
    GPIO.setup(pin, GPIO.IN)

print('Running on:', GPIO.__name__)
print('Digital Sensors test started (Press Ctrl+C to stop)...')

try:
    while True:
        states = [f'{name}: {GPIO.input(pin)}' for name, pin in SENSORS.items()]
        print(' | '.join(states))
        time.sleep(0.5)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    GPIO.cleanup()
