import subprocess

print("=== Nmap Scanner ===")

# check nmap
try:
    subprocess.run(["nmap","--version"], stdout=subprocess.PIPE)
except:
    print("Nmap is not installed")
    exit()

target = input("Enter target IP or network: ")

print("\nScan Types")
print("1. Host Discovery")
print("2. Port Scan (1-1000)")
print("3. Custom Port Range")
print("4. Service Version Detection")
print("5. OS Detection")

choice = input("Enter choice: ")

if choice == "1":
    command = ["nmap","-sn",target]

elif choice == "2":
    command = ["nmap",target]

elif choice == "3":
    ports = input("Enter port range (example 20-80): ")
    command = ["nmap","-p",ports,target]

elif choice == "4":
    command = ["nmap","-sV",target]

elif choice == "5":
    command = ["nmap","-O",target]

else:
    print("Invalid option")
    exit()

print("\nScanning...")

try:
    result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    print(result.stdout)


except subprocess.TimeoutExpired:
    print("Scan timed out")