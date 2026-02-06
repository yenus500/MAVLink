import serial

ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
ser.write(b'hello from A\n')
ser.close()
