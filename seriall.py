import serial       # Import the PySerial library for serial port communication
import time         # Import time module (not used here, but useful for delays)

# Open and configure the serial port
ser = serial.Serial(
    port='/dev/ttyUSB0',       # Set the serial port name (change as needed, e.g., 'COM3' on Windows)
    baudrate=57600,            # Communication speed in bits per second
    bytesize=serial.EIGHTBITS, # Set data size to 8 bits
    parity=serial.PARITY_NONE, # No parity bit
    stopbits=serial.STOPBITS_ONE, # Use one stop bit
    timeout=1                  # Set timeout to 1 second (blocking read waits max 1s)
)

# Check if the serial port opened successfully
if ser.is_open:
    print("✅ Serial port opened successfully")

# Prepare a command/message to send as raw bytes
command = b'hello\n'           # The b prefix denotes a byte string; \n adds newline for proper termination
ser.write(command)             # Send the byte command over the serial port
print("➡️ Sent:", command)      # Print what was sent

# Attempt to read a response from the serial device
try:
    response = ser.readline()  # Read one line (until \n or timeout)
    print("⬅️ Received:", response)  # Print the received response
except serial.SerialTimeoutException:
    print("⚠️ Read timed out")      # Handle case where no data was received in time

# Close the serial port to free the resource
ser.close()
