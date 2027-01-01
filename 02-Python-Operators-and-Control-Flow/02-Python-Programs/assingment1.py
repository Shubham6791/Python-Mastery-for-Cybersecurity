raw_input = input("Enter comma-separated ports (e.g., 80, 443, 8080): ")

valid_ports = []
invalid_entries = []

for item in raw_input.split(","):
    port_str = item.strip()
    
    if port_str.isdigit() and 1 <= int(port_str) <= 65535:
        valid_ports.append(int(port_str))
    else:
        invalid_entries.append(port_str)

print("Valid ports:", valid_ports)
if invalid_entries:
    print("Invalid entries:", invalid_entries)
