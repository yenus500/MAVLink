from pymavlink import mavutil

# Connect to MAVLink source (SITL, real drone, etc.)
master = mavutil.mavlink_connection('udp:127.0.0.1:14550', force_mavlink1=True)

while True:
    msg = master.recv_match(blocking=True)
    if msg:
        m = msg.get_msgbuf()  # Raw bytes

        print(f"STX:        {m[0]:#04x}")
        print(f"LENGTH:     {m[1]} bytes")
        print(f"SEQ:        {m[2]}")
        print(f"SYSID:      {m[3]}")
        print(f"COMPID:     {m[4]}")
        print(f"MSGID:      {m[5]}")
        print(f"PAYLOAD:    {m[6:-2]}")
        print(f"CHECKSUM:   {m[-2:]}")
        print("-" * 40)
