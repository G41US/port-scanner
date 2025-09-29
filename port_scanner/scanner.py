import socket
from typing import List, Tuple

COMMON_PORTS = [22, 80, 443, 21, 25, 110, 143, 3306, 8080]

def parse_ports(ports_arg: str) -> List[int]:
    if not ports_arg:
        return COMMON_PORTS
    ports = set()
    for part in ports_arg.split(','):
        part = part.strip()
        if '-' in part:
            start, end = part.split('-',1)
            ports.update(range(int(start), int(end)+1))
        else:
            ports.add(int(part))
    return sorted(ports)

def scan_host(host: str, ports: List[int], timeout: float = 0.5) -> List[Tuple[int, str]]:
    open_ports = []
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        try:
            res = s.connect_ex((host, port))
            if res == 0:
                try:
                    banner = s.recv(1024).decode(errors='ignore').strip()
                except Exception:
                    banner = ''
                open_ports.append((port, banner))
        except Exception:
            pass
        finally:
            s.close()
    return open_ports
