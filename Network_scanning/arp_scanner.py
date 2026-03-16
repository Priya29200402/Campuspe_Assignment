import subprocess
import re

print(" ARP Scanner ")

result = subprocess.run(["arp", "-a"], capture_output=True, text=True)

output = result.stdout

pattern = r'(\d+\.\d+\.\d+\.\d+).*?([0-9a-fA-F:]{17})'

matches = re.findall(pattern, output)

print("\nIP Address\t\tMAC Address")
print("\n\n")

for ip, mac in matches:
    print(ip,"\t",mac)

print("\nTotal Entries:", len(matches))
