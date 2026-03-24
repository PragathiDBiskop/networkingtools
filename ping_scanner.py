import os

target = input("Enter IP or website: ")

response = os.system(f"ping -c 1 {target}")

if response == 0:
    print("Host is Active")
else:
    print("Host is Inactive")
