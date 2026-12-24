import asyncio
from bleak import BleakClient, BleakScanner

ADAPTER_NAME = "OBDBLE"


async def main():
    device = await BleakScanner.find_device_by_name(name=ADAPTER_NAME)
    if device is None:
        print(
            "Device not found! Check if ignition is ON and phone DISCONNECTED from device.")
        return

    async with BleakClient(device) as client:
        for service in client.services:
            print(f"Service UUID: {service.uuid}")
            for characteristic in service.characteristics:
                print(
                    f"    Characteristic UUID: {characteristic.uuid}, Characteristic properties: {characteristic.properties}")

asyncio.run(main())
