import socket
import time

# take input
ip = input("Enter IP: ")
ports = input("Enter ports (example 21,22,80): ")

# convert ports into list
port_list = ports.split(",")

# start time
start = time.time()

# open file
file = open("scan_results.txt", "w")

print("Scanning...\n")

# check ports one by one
for p in port_list:
    port = int(p)

    s = socket.socket()
    result = s.connect_ex((ip, port))

    if result == 0:
        print("Port", port, "OPEN")
        file.write("Port " + str(port) + " OPEN\n")
    else:
        print("Port", port, "CLOSED")
        file.write("Port " + str(port) + " CLOSED\n")

    s.close()

# end time
end = time.time()

# calculate duration
duration = round(end - start, 2)

# write duration in file
file.write("Time taken: " + str(duration) + " seconds\n")

file.close()

print("\nDone! Check scan_results.txt")
print("Scan Time:", duration, "seconds")
