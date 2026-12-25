def parse_rpm(response):
    data = bytes.fromhex(response)
    if len(data) < 4 or data[0] != 0x41 or data[1] != 0x0C:
        raise ValueError(f"Not an RPM response: {response}")
    a = data[2]
    b = data[3]
    return (a*256 + b)/4
