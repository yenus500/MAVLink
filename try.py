import asyncio
import logging
from mavsdk import System

logging.basicConfig(level=logging.INFO)

async def print_telemetry(drone):
    """Continuously print telemetry while flying."""
    async for position in drone.telemetry.position():
        async for battery in drone.telemetry.battery():
            logging.info(
                f"GPS: Lat {position.latitude:.6f}, Lon {position.longitude:.6f}, "
                f"Alt {position.relative_altitude_m:.2f} m | Battery: {battery.remaining_percent*100:.0f}%"
            )
        await asyncio.sleep(1)

async def run():
    # Connect to SITL
    drone = System()
    await drone.connect(system_address="udp://:14550")

    # Wait for GPS fix
    print("Waiting for GPS fix...")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok and health.is_home_position_ok:
            print("-- GPS ready!")
            await asyncio.sleep(2)  # stabilize GPS
            break

    # Arm and takeoff
    print("-- Arming")
    await drone.action.arm()
    await asyncio.sleep(2)
    print("-- Taking off")
    await drone.action.takeoff()
    await asyncio.sleep(5)

    # Start telemetry task
    telemetry_task = asyncio.create_task(print_telemetry(drone))

    # Triangle waypoints
    waypoints = [
        (47.397742, 8.545594, 10),  # Point A
        (47.398000, 8.545800, 10),  # Point B
        (47.397900, 8.545400, 10),  # Point C
    ]

    for lat, lon, alt in waypoints:
        print(f"-- Flying to Lat {lat}, Lon {lon}, Alt {alt}")
        await drone.action.goto_location(lat, lon, alt, 0)
        await asyncio.sleep(5)  # hover at each waypoint

    # Land
    print("-- Landing")
    await drone.action.land()

    # Stop telemetry
    telemetry_task.cancel()

if __name__ == "__main__":
    asyncio.run(run())
