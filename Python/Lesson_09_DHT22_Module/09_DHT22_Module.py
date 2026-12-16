import time
import board
import adafruit_dht

dht_device = adafruit_dht.DHT22(board.D4, use_pulseio=False)

print('DHT22 sensor test started (Press Ctrl+C to stop)...')

try:
    while True:
        try:
            temperature = dht_device.temperature
            humidity = dht_device.humidity
            if temperature is not None and humidity is not None:
                print(f'Temp: {temperature:.1f} C | Humidity: {humidity:.1f} %')
        except RuntimeError:
            pass
        time.sleep(2)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    dht_device.exit()
