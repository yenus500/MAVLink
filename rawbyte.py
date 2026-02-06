import binascii

def detect_mavlink_version(raw_bytes):
    # Check if there is at least 1 byte
    if len(raw_bytes) < 1:
        return "❌ Not enough data to detect MAVLink version"
    
    start_byte = raw_bytes[0]

    if start_byte == 0xFE:
        return "✅ Detected MAVLink 1 (start byte 0xFE)"
    elif start_byte == 0xFD:
        return "✅ Detected MAVLink 2 (start byte 0xFD)"
    else:
        return f"❌ Unknown start byte: 0x{start_byte:02X} (not MAVLink 1 or 2)"

# Example MAVLink 1 heartbeat packet (raw bytes)
example_raw_hex = "fe09000101000403d014"
raw_bytes = bytes.fromhex(example_raw_hex)

print("Raw bytes (hex):", binascii.hexlify(raw_bytes))
print(detect_mavlink_version(raw_bytes))
