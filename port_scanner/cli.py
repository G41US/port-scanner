import argparse
from .scanner import parse_ports, scan_host

def main():
    parser = argparse.ArgumentParser(description='Simple port scanner')
    parser.add_argument('host', help='Host or IP to scan')
    parser.add_argument('--ports', '-p', default='', help='Comma separated ports or ranges, e.g. 20-80,443')
    args = parser.parse_args()
    ports = parse_ports(args.ports)
    results = scan_host(args.host, ports)
    if not results:
        print('No open ports found')
    else:
        print('Open ports:')
        for p, banner in results:
            line = f' - {p}'
            if banner:
                line += f' ({banner})'
            print(line)

if __name__ == '__main__':
    main()
