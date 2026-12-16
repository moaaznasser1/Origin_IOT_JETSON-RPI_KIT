import os
import time
import serial

ports = ['/dev/ttyUSB0', '/dev/ttyACM0', '/dev/ttyTHS1', '/dev/serial0']
bridge_port = next((p for p in ports if os.path.exists(p)), None)

if not bridge_port:
    print('No Arduino Nano UART/USB bridge port found!')
    exit(1)

ser = serial.Serial(bridge_port, baudrate=9600, timeout=1)
print('Reading Analog Bridge from Arduino Nano on:', bridge_port)

try:
    while True:
        if ser.in_waiting > 0:
            line = ser.readline().decode('utf-8', errors='ignore').strip()
            if line:
                print('Analog Data:', line)
        time.sleep(0.05)
except KeyboardInterrupt:
    print('Stopped.')
finally:
    ser.close()
