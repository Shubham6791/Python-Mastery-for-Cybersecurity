ports = [21 , 22 , 23 , 53 , 80 , 443 , 8080]
for port in ports:
    if port == 21:
        service = "ftp"
    elif port == 22:
        service = "ssh"
    elif port == 23:
        service = "telnet"
    elif port == 53:
        service = "dns"
    elif port == 80:
        service = "http"
    elif port == 443:
        service = "https"
    elif port == 8080:
        service = "unknown"
    else:
        service = "undetected"
    print(f"{port} : {service}")
