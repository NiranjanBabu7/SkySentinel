import asyncio
from mavsdk import System

class DroneNode:
    def __init__(self):
        self.drone = System()

    async def connect(self):
        await self.drone.connect(system_address="udp://:14540")
        print("Drone connected")

    async def arm_and_takeoff(self, altitude=10):
        print("Arming drone...")
        await self.drone.action.arm()
        await self.drone.action.takeoff()
        await asyncio.sleep(5)
        print(f"Ascending to {altitude} meters")
        await self.drone.action.goto_location(0, 0, altitude, 0)

    async def land(self):
        print("Landing drone...")
        await self.drone.action.land()

async def main():
    node = DroneNode()
    await node.connect()
    await node.arm_and_takeoff(altitude=10)
    await asyncio.sleep(10)
    await node.land()

if __name__ == "__main__":
    asyncio.run(main())
