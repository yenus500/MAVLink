from dronekit import connect, VehicleMode, LocationGlobalRelative
import time
import math

# Connect to drones
leader = connect("127.0.0.1:14550", wait_ready=True)
right  = connect("127.0.0.1:14552", wait_ready=True)
left   = connect("127.0.0.1:14554", wait_ready=True)

# Function to compute GPS offset for triangle formation
def offset_location(lat, lon, heading_deg, forward_m, right_m):
    R = 6378137.0
    heading = math.radians(heading_deg)
    dx = forward_m * math.cos(heading) - right_m * math.sin(heading)
    dy = forward_m * math.sin(heading) + right_m * math.cos(heading)
    new_lat = lat + dx / R
    new_lon = lon + dy / (R * math.cos(math.radians(lat)))
    return new_lat, new_lon

# Arm & takeoff
def arm_and_takeoff(vehicle, alt):
    vehicle.mode = VehicleMode("GUIDED")
    vehicle.armed = True
    while not vehicle.armed:
        time.sleep(0.5)
    vehicle.simple_takeoff(alt)
    while True:
        if vehicle.location.global_relative_frame.alt >= alt * 0.95:
            break
        time.sleep(0.5)

# Takeoff all drones
arm_and_takeoff(leader, 10)
arm_and_takeoff(right, 10)
arm_and_takeoff(left, 10)

print("All drones are airborne! Flying automatically in triangle formation...")

# Automatic leader movement parameters
speed = 2  # meters per second forward
update_interval = 0.5  # seconds

while True:
    # Leader position
    latL = leader.location.global_relative_frame.lat
    lonL = leader.location.global_relative_frame.lon
    hdgL = leader.heading
    altL = leader.location.global_relative_frame.alt

    # Move leader forward by small distance
    delta = speed * update_interval
    target_lat = latL + (delta / 6378137.0)  # approx latitude increment
    target_lon = lonL  # keep same longitude
    leader.simple_goto(LocationGlobalRelative(target_lat, target_lon, altL))

    # Triangle formation offsets
    right_lat, right_lon = offset_location(target_lat, target_lon, hdgL, -10, 7)
    left_lat, left_lon   = offset_location(target_lat, target_lon, hdgL, -10, -7)

    right.simple_goto(LocationGlobalRelative(right_lat, right_lon, altL))
    left.simple_goto(LocationGlobalRelative(left_lat, left_lon, altL))

    time.sleep(update_interval)
