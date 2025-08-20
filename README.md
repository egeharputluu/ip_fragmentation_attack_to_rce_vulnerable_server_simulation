# ip_fragmentation_attack_to_rce_vulnerable_server_simulation
This project demonstrates how IP fragmentation can be used to bypass intermediate security systems (such as firewalls or IDS/IPS) and exploit a Remote Code Execution (RCE) vulnerable UDP server.
The attack leverages fragmented UDP payloads to conceal malicious commands until they are reassembled at the target host.

Project Components

Attacker Script (3_attacker.py)

Uses Scapy to craft and fragment malicious UDP packets.

Dynamically finds a safe padding length so that dangerous commands (e.g., del /f /q secret.txt) are never visible as a whole in any single fragment.

Sends the crafted fragments to the target server with proper offsets for reassembly.

Vulnerable Server (1_target_udp_server.py)

A simple UDP server that reassembles fragmented packets.

After reassembly, it directly executes the received payload using os.system().

This design introduces a critical Remote Code Execution vulnerability.

Attack Workflow

The attacker crafts a payload with padding (echo. &&) + malicious command (del /f /q secret.txt).

The payload is fragmented into smaller UDP packets, ensuring no single fragment contains the complete command string.

Intermediate security systems that do not perform deep reassembly checks fail to detect the malicious payload.

Once the target UDP server reassembles the fragments, the malicious command is executed.


How to Run

Start the vulnerable UDP server:

python3 1_target_udp_server.py


Run the attacker script (requires root/administrator privileges for raw sockets):

sudo python3 3_attacker.py


Watch the server’s console output. If the attack is successful, the malicious command (e.g., deleting secret.txt) will be executed.




Disclaimer

This project is for educational and research purposes only.
Do NOT deploy or test it against any system without explicit permission.
The purpose of this project is to raise awareness about:

How IP fragmentation can evade network security devices.

The importance of secure coding practices (never directly execute unvalidated user input).
