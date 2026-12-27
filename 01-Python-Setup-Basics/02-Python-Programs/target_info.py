#!/usr/bin/env python3

# Store and display target details

target_ip = input("Target IP: ")
service = input("Service name (e.g., ssh, http): ")
port = int(input("Port number: "))

print("\n[+] Target Summary")
print(f"    IP Address : {target_ip}")
print(f"    Service    : {service}")
print(f"    Port       : {port}")
