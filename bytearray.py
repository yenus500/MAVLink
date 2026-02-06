# Function to compute MAVLink 1.0 CRC (X.25 / MCRF4XX)
def mavlink_crc_x25(buffer: bytes) -> int:
    crc = 0xFFFF
    for b in buffer:
        crc ^= b
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0x8408
            else:
                crc >>= 1
    return crc & 0xFFFF

# Define the payload for a HEARTBEAT message
payload = bytearray([
    0x00, 0x00, 0x00, 0x00,   # custom_mode
    0x06,                     # type
    0x03,                     # autopilot
    0x51,                     # base_mode
    0x04,                     # system_status
    0x03                      # mavlink_version
])

msg_id = 0       # HEARTBEAT message ID
extra_crc = 0x32 # extra CRC value for HEARTBEAT

# Combine payload + message ID + extra CRC
crc_input = payload + bytearray([msg_id]) + bytearray([extra_crc])

# Calculate CRC
crc = mavlink_crc_x25(crc_input)
crc_low = crc & 0xFF
crc_high = (crc >> 8) & 0xFF

print(f"CRC: {crc:04X} → low: {crc_low:02X}, high: {crc_high:02X}")
