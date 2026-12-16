import os
import time
import serial

ports = ['/dev/ttyTHS1', '/dev/serial0', '/dev/ttyAMA0', '/dev/ttyS0']
uart_port = next((p for p in ports if os.path.exists(p)), None)

if not uart_port:
    print('No UART port found!')
    exit(1)

ser = serial.Serial(uart_port, baudrate=9600, timeout=1)
print('Testing UART Loopback on:', uart_port)

try:
    ser.reset_input_buffer()
    message = 'Hello Jetson and RPi!'
    ser.write(message.encode('utf-8'))
    time.sleep(0.1)
    received = ser.read(len(message)).decode('utf-8', errors='ignore')
    print('Sent:', message)
    print('Received:', received)
    if received == message:
        print('UART Loopback Test: PASSED')
    else:
        print('UART Loopback Test: FAILED')
finally:
    ser.close()
