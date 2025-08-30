import socket
import pandas as pd

def resolve_domain(ip_list):
    domain_list = []
    for ip in ip_list:
        try:
            domain = socket.gethostbyaddr(ip)[0]
            domain_list.append((domain, ip))
        except socket.herror:
            domain_list.append(("Unable to resolve domain name", ip))
    return domain_list

def read_ip_list_from_file(file_path):
    with open(file_path, "r") as file:
        return [line.strip() for line in file]

print("Resolver at work...")

ip_list = read_ip_list_from_file("hosts")
domain_list = resolve_domain(ip_list)
df = pd.DataFrame(domain_list, columns=["Domain", "IP"])
df.to_excel("results.xlsx", index=False)

print("Completed!")
