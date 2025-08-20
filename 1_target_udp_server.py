import socket
import os

SERVER_IP = '127.0.0.1'
SERVER_PORT = 12345
BUFFER_SIZE = 16384  #Max size of total packets to be received

def start_udp_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((SERVER_IP, SERVER_PORT))
    print(f"[+] UDP Server {SERVER_IP}:{SERVER_PORT} is listening...")

    while True:
        try:
            data, addr = sock.recvfrom(BUFFER_SIZE)
            full_command = data.decode('utf-8').strip()

            print(f"\n[✓] IP Fragments reassambled. Command received:")
            print(f"[{addr[0]}:{addr[1]}] -> {repr(full_command)}")

            print(f"[>] Command executing...")
            os.system(full_command)
            print("--- Command executed ---\n")

        except Exception as e:
            print(f"[!] An error occured: {e}")
            break

if __name__ == "__main__":
    start_udp_server()
