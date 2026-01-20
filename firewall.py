import psutil
import time
from datetime import datetime

RULES_FILE = "rules.txt"
LOG_FILE = "firewall.log"

blocked_ips = set()
blocked_ports = set()

def load_rules():
    global blocked_ips, blocked_ports
    blocked_ips.clear()
    blocked_ports.clear()

    with open(RULES_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("BLOCK_IP"):
                blocked_ips.add(line.split()[1])
            elif line.startswith("BLOCK_PORT"):
                blocked_ports.add(int(line.split()[1]))

def log_event(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {message}\n")

def firewall_monitor():
    print("[+] Personal Firewall Started...")
    load_rules()

    while True:
        connections = psutil.net_connections(kind='inet')

        for conn in connections:
            if conn.raddr:
                remote_ip = conn.raddr.ip
                remote_port = conn.raddr.port

                if remote_ip in blocked_ips:
                    log_event(f"BLOCKED IP: {remote_ip}")
                    print(f"[BLOCKED] IP {remote_ip}")

                if remote_port in blocked_ports:
                    log_event(f"BLOCKED PORT: {remote_port}")
                    print(f"[BLOCKED] PORT {remote_port}")

        time.sleep(5)

if __name__ == "__main__":
    firewall_monitor()
