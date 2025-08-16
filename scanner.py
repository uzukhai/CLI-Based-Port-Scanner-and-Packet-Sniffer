import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((target, port))
            if result == 0:
                return port
    except Exception:
        pass
    return None

def run_scan(target, port_range):
    open_ports = []
    ports = []

    # Handle port range input
    if port_range:
        if "-" in port_range:
            start, end = map(int, port_range.split("-"))
            ports = range(start, end + 1)
        else:
            ports = [int(port_range)]
    else:
        ports = range(1, 1025)  # default: common ports

    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(lambda p: scan_port(target, p), ports)

    return [port for port in results if port is not None]