import uuid
import platform
import hashlib
import json
import os
import subprocess
import re

def get_mac_address():
    output = subprocess.check_output("getmac", shell=True).decode()
    for line in output.strip().split('\n'):
        if "Media disconnected" not in line:
            match = re.search(r'([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})', line)
            if match:
                return match.group().replace("-", ":")
    return "00:00:00:00:00:00"  # fallback if none found


def get_machine_fingerprint():
    node = platform.node()
    system = platform.system()
    machine = platform.machine()
    processor = platform.processor()

    print("\n[DEBUG] Fingerprint components:")
    print("Node     :", node)
    print("System   :", system)
    print("Machine  :", machine)
    print("Processor:", processor)

    data = node + system + machine + processor
    return hashlib.sha256(data.encode()).hexdigest()


def get_project_id():
    return input("Enter Project ID or Company Name: ").strip()


def collect_identifiers():
    identifiers = {
        "mac": get_mac_address(),
        "fingerprint": get_machine_fingerprint(),
        "project_id": get_project_id(),
    }

    # Save to JSON
    with open("identifiers.json", "w") as f:
        json.dump(identifiers, f, indent=4)

    print("\n✅ Identifiers saved to identifiers.json")
    print(json.dumps(identifiers, indent=4))


if __name__ == "__main__":
    collect_identifiers()

