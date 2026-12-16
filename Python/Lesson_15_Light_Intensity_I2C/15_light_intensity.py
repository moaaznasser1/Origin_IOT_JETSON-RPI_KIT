import time
import smbus2

BUS_ID = 1
BH1750_ADDR = 0x23
CONTINUOUS_HIGH_RES = 0x10

bus = smbus2.SMBus(BUS_ID)
print('Light Intensity I2C sensor test started (Press Ctrl+C to stop)...')

try:
    while True:
        data = bus.read_i2c_block_data(BH1750_ADDR, CONTINUOUS_HIGH_RES, 2)
        lux = ((data[0] << 8) | data[1]) / 1.2
        print(f'Light Intensity: {lux:.2f} lx')
        time.sleep(0.5)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    bus.close()
