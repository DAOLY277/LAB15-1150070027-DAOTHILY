# Xoa dong nay, tu go ma theo hinh trong tai lieu Lab 6.
import socket
import os

PORT = int(os.getenv("LAB6_PORT", "8080"))

for port in [80, 443, PORT]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(3)

        try:
            result = sock.connect_ex(("127.0.0.1", port))

            if result == 0:
                status = "OPEN"
            elif result in (10061, 111):
                status = "CLOSED (refused)"
            else:
                status = f"UNKNOWN ({result})"

        except OSError as error:
            status = f"UNKNOWN ({type(error).__name__})"

        print(f"Port {port}: {status}")