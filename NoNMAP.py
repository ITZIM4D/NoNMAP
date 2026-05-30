import socket
import sys
import json

# Check if argvLen is correct
if len(sys.argv) != 2:
    print("Invalid argument length")
    exit()

# Read the command line arguments for port and IP
scanIP = sys.argv[1]

print("Scanning common ports on %s" %(scanIP))

# Loop through first 1000 ports
for port in range(1, 1001):
    try:
        s = socket.socket()        
        s.settimeout(0.1)
        s.connect((scanIP, port))
        print("Port %s is open" %(port))
        s.close() 
    except:
        pass
