import subprocess
import platform
import re

def ping_host(host):

    system = platform.system()

    if system == "Windows":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    result = subprocess.run(command, capture_output=True, text=True)

    print("\nHost:", host)

    if result.returncode == 0:
        print("Status: Reachable")

        times = re.findall(r'time[=<]([\d\.]+)', result.stdout)

        if times:
            avg = sum(float(t) for t in times) / len(times)
            print("Average Time:", round(avg,2), "ms")
    else:
        print("Status: Unreachable")


print(" Ping Scanner ")

hosts = input("Enter hostnames or IPs (comma separated): ")

host_list = hosts.split(",")

for host in host_list:
    ping_host(host.strip())