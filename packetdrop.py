from pymavlink import mavutil

# === MAVLink Packet Drop Detection ===

# Initialize counters
last_seq = None            # Stores last received sequence number
packets_received = 0       # Count of packets received
packets_dropped = 0        # Count of detected dropped packets

# Define packet processing function
def on_packet_received(packet):
    global last_seq, packets_received, packets_dropped

    seq = packet.get_seq()  # ✅ Correct way to get MAVLink sequence number

    packets_received += 1

    if last_seq is not None:
        expected_seq = (last_seq + 1) % 256
        if seq != expected_seq:
            dropped = (seq - expected_seq) % 256
            packets_dropped += dropped
            print(f"⚠️ Detected {dropped} dropped packet(s)! (Expected: {expected_seq}, Got: {seq})")

    last_seq = seq

    print(f"✅ Received packet #{packets_received}, Sequence: {seq}, Total Dropped: {packets_dropped}")

# === Connect to MAVLink Source ===
master = mavutil.mavlink_connection('udp:127.0.0.1:14550')  # Replace with your actual connection
master.wait_heartbeat()
print("✅ Connected to vehicle")

# === Main Loop ===
while True:
    pkt = master.recv_msg()
    if pkt:
        on_packet_received(pkt)
