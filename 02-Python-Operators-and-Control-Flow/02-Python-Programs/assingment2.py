ip_inventory = [
    "192.168.1.1",
    "",
    "   ",
    "10.0.0.5",
    "172.16.0.12",
    ""
]

# Filter out empty/whitespace strings and keep cleaned IPs
valid_ips = [ip.strip() for ip in ip_inventory if ip.strip()]

# Print remaining entries with 1-based line numbers
for line_num, ip in enumerate(valid_ips, start=1):
    print(f"{line_num}. {ip}")

