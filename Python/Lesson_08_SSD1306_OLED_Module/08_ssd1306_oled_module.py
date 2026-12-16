import time
from luma.core.interface.serial import i2c
from luma.core.render import canvas
from luma.oled.device import ssd1306

serial = i2c(port=1, address=0x3C)
device = ssd1306(serial, width=128, height=64)

print('SSD1306 OLED test started (Press Ctrl+C to stop)...')

counter = 0

try:
    while True:
        with canvas(device) as draw:
            draw.rectangle(device.bounding_box, outline='white', fill='black')
            draw.text((10, 12), 'ORIGIN IoT Kit', fill='white')
            draw.text((10, 30), 'Jetson and RPi Ready', fill='white')
            draw.text((10, 46), f'Count: {counter}', fill='white')
        print('OLED Frame:', counter)
        counter += 1
        time.sleep(1)
except KeyboardInterrupt:
    device.clear()
    print('Stopped.')
