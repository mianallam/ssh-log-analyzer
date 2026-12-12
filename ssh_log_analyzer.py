import os

folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "auth.log")

LIMIT = 3          
ip_counts = {}     

with open(path) as file:
    for line in file:
        if "Failed password" in line:
            parts = line.split()
            from_index = parts.index("from")
            ip = parts[from_index + 1]
            if ip in ip_counts:
                ip_counts[ip] += 1
            else:
                ip_counts[ip] = 1

for ip in ip_counts:
    if ip_counts[ip] >= LIMIT:
        print("WARNING:", ip, "has", ip_counts[ip], "failed logins")