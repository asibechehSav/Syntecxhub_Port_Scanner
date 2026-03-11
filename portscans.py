# Syntexhub Project
import socket
import threading
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="port_scan.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def scan_port(host, port, timeout=1):
    """Attempt to connect to a given port on the host."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))  # 0 = success
        if result == 0:
            print(f"[OPEN] {host}:{port}")
            logging.info(f"OPEN - {host}:{port}")
        else:
            print(f"[CLOSED] {host}:{port}")
            logging.info(f"CLOSED - {host}:{port}")
        sock.close()
    except socket.timeout:
        print(f"[TIMEOUT] {host}:{port}")
        logging.warning(f"TIMEOUT - {host}:{port}")
    except Exception as e:
        print(f"[ERROR] {host}:{port} - {e}")
        logging.error(f"ERROR - {host}:{port} - {e}")

def scan_range(host, start_port, end_port):
    """Scan a range of ports on a given host using threads."""
    print(f"Starting scan on {host} from port {start_port} to {end_port}")
    logging.info(f"Scan started on {host} ({start_port}-{end_port})")

    threads = []
    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(host, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Scan complete.")
    logging.info("Scan complete.")

if __name__ == "__main__":
    target_host = input("Enter host (IP or domain): ").strip()
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    start_time = datetime.now()
    scan_range(target_host, start_port, end_port)
    end_time = datetime.now()

    print(f"Total scan time: {end_time - start_time}")
    logging.info(f"Total scan time: {end_time - start_time}")
