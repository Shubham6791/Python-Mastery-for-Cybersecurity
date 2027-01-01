ports = int(input("Enter the number of ports: "))
if ports == 22:
    print("SSH port detected.")
elif ports == 80:
    print("HTTP port detected.")
elif ports == 443:
    print("HTTPS port detected.")
elif ports == 53:
    print("FTP port detected.")
else:
    print("Unknown port detected.")        