import socket 
import sys 
from datetime import datetime 


def scan_port(target, ports ):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        sock.close()
        return result ==0
    except:
        return False
    
def scan_target(target, start = 1 , end = 1024):
    print(f"\n[*] Scanning target : {target}")
    print(f"[*] Ports: {start} - {end}")
    print(f"[*] Started: {datetime.now()}")
    print("-" * 40)

    open_ports = []
    for port in range (start,end + 1):
        if scan_port(target, port):
            print(f"[+] Port {port} OPEN")
            open_ports.append(port)

    print("-"*40)
    print(f"[*] Scan complete. {len(open_ports)} open ports found.")
    return open_ports

if __name__ == "__main__":
    if len(sys.argv) <2:
        print("Usage: python3 scanner.py <target>")
        print("Example: python3 scanner.py 127.0.0.1")
        sys.exit(1)
    
    target = sys.argv[1]
    scan_target(target)