#!/usr/bin/env python3

import sys

if len(sys.argv) != 4:
    print("Usage: ./target_info.py <IP> <Service> <Port>")
    sys.exit(1)

target_ip = sys.argv[1]
service = sys.argv[2]
port = int(sys.argv[3])

print("\n[+] Target Summary")
print(f"    IP Address : {target_ip}")
print(f"    Service    : {service}")
print(f"    Port       : {port}")

