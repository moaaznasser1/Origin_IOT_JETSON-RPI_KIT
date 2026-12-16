import time

try:
    import RPi.GPIO as GPIO
except ImportError:
    import Jetson.GPIO as GPIO

BUZZER_PIN = 32

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

notes = [262, 294, 330, 349, 392, 440, 494, 523]
pwm = GPIO.PWM(BUZZER_PIN, notes[0])

print('Running on:', GPIO.__name__)
print('Passive Buzzer test started (Press Ctrl+C to stop)...')

try:
    pwm.start(50)
    while True:
        for freq in notes:
            pwm.ChangeFrequency(freq)
            print('Frequency (Hz):', freq)
            time.sleep(0.3)
        pwm.ChangeDutyCycle(0)
        time.sleep(0.5)
        pwm.ChangeDutyCycle(50)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    pwm.stop()
    GPIO.cleanup()
