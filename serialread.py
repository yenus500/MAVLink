import serial

ser = serial.Serial('/dev/pts/4', 9600, timeout=1)
data = ser.readline()
print("Received:", data)
ser.close()
