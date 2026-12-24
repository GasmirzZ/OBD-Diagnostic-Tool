import asyncio
from datetime import datetime
from bleak import BleakClient, BleakScanner

ADAPTER_NAME = "OBDBLE"
NOTIFY_UUID = "0000fff1-0000-1000-8000-00805f9b34fb"
WRITE_UUID = "0000fff2-0000-1000-8000-00805f9b34fb"
LOG_FILE = "phase1-passat.log"

ADAPTER_COMMANDS = {"ATZ", "ATI", "AT@1", "ATRV", "ATE0", "ATE1", "ATSP0", "ATSP6",
                    "ATDP", "ATDPN", "ATH0", "ATH1", }
READ_ONLY_MODES = ("01", "09")


def is_allowed(command):
    return command in ADAPTER_COMMANDS or command.startswith(READ_ONLY_MODES)


def save_to_log(direction, data):
    timestamp = datetime.now().strftime("%H:%M:%S")
    with open(LOG_FILE, "a") as log_file:
        log_file.write(f"{timestamp} {direction} {data!r}\n")


def handle_notification(_characteristic, data):
    save_to_log("RX", bytes(data))
    text = data.decode("ascii", errors="replace")
    print(text.replace("\r", "\n"), end="", flush=True)


async def main():
    device = await BleakScanner.find_device_by_name(ADAPTER_NAME)
    if device is None:
        print(
            "Device not found! Check if ignition is ON and phone DISCONNECTED from device.")
        return

    async with BleakClient(device) as client:
        await client.start_notify(NOTIFY_UUID, handle_notification)
        print("Connected. Type a command or 'quit'.")
        while True:
            line = await asyncio.to_thread(input)
            command = line.replace(" ", "").upper()
            if command == "QUIT":
                break
            if not is_allowed(command):
                print(f"Blocked, not on the safe list: {command}")
                continue
            data = (command + "\r").encode("ascii")
            save_to_log("TX", data)
            await client.write_gatt_char(WRITE_UUID, data, response=True)


asyncio.run(main())
