import os
import time
import spidev

spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1000000

log_file = 'sd_card_log.txt'
print('SPI Bus 0 Device 0 initialized for SD Card Module.')

try:
    for i in range(5):
        resp = spi.xfer2([0xFF])
        entry = f'Sample {i + 1} | SPI Response: {resp[0]} | Time: {time.time():.2f}\n'
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(entry)
        print(entry.strip())
        time.sleep(0.3)
    if os.path.exists(log_file):
        os.remove(log_file)
    print('SD Card SPI and logging test completed.')
finally:
    spi.close()
