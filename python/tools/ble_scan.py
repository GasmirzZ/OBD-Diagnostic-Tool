import asyncio
from bleak import BleakScanner


async def main():
    list_of_devices = await BleakScanner.discover(timeout=10, return_adv=True)
    for address, (_device, adv) in list_of_devices.items():
        print(
            f"Address: {address} | Name: {adv.local_name} | RSSI: {adv.rssi}")


asyncio.run(main())
