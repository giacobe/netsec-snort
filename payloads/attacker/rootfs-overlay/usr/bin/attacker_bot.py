#!/usr/bin/env python3
import socket, random, os, time, threading
SNORT_IP     = "10.0.0.10"
INFO_PORT    = 8888
CONTROL_PORT = 9999
PAYLOADS = ["ghost", "eagle", "kitkat", "popcorn"]
PORTS    = [21, 22, 25, 53, 80, 443, 3306, 8080, 8443]
METHODS  = ["udp_flood", "udp_flood", "udp_burst"]
def setup_network():
    print("[*] Waiting for eth0...")
    while os.system("ip link show eth0 > /dev/null 2>&1") != 0:
        time.sleep(1)
    octet = random.randint(20, 200)
    ip    = f"10.0.0.{octet}"
    os.system("ip link set eth0 up")
    os.system("ip addr flush dev eth0")
    os.system(f"ip addr add {ip}/24 dev eth0")
    print(f"[*] Identity : {ip}")
    return ip, octet
def register_attack(ip, port, payload):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(f"ATTACK_INFO|{ip}|{port}|{payload}".encode(), (SNORT_IP, INFO_PORT))
    s.close()
    print("[*] ATTACK_INFO sent to Snort.")
def control_listener(state):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("0.0.0.0", CONTROL_PORT))
    s.settimeout(2)
    while state["running"]:
        try:
            data, _ = s.recvfrom(256)
            if data.decode().strip() == "STOP":
                print("\n[!] STOP received — shutting down.")
                state["running"] = False
        except socket.timeout:
            pass
def attack_loop(state, port, payload):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    pkt = payload.encode()
    seq = 0
    while state["running"]:
        s.sendto(f"PKT:{seq} {pkt.decode()}".encode(), (SNORT_IP, port))
        seq += 1
        time.sleep(0.2)
def main():
    time.sleep(2)
    ip, octet = setup_network()
    payload = random.choice(PAYLOADS)
    port    = random.choice(PORTS)
    method  = random.choice(METHODS)
    flag    = f"{payload}_{octet}_{port}"
    print(f"[*] Payload  : {payload}")
    print(f"[*] Target   : {SNORT_IP}:{port}")
    print(f"[*] Method   : {method}")
    print(f"[!] FLAG     : {flag}")
    time.sleep(1)
    register_attack(ip, port, payload)
    state = {"running": True}
    t = threading.Thread(target=control_listener, args=(state,), daemon=True)
    t.start()
    print(f"[*] Flooding {SNORT_IP}:{port} continuously...")
    attack_loop(state, port, payload)
if __name__ == "__main__":
    main()
