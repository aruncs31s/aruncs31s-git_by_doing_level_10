# Author : Arun CS
# Github : github.com/aruncs31s
from code import get_nuclear_launch_code
import hashlib
lauch_hash = "d285e7715a4d7ea46b41a375673cb2f1"

print("Level 10: Nuclear Launch Code Retrieval")
print("=========================================")
print("Objective: Retrieve the nuclear launch code using the provided functions.")
print("")

username = input("Enter your username: ")
password = input("Enter your password: ")

if lauch_hash != hashlib.md5(get_nuclear_launch_code(username, password).encode()).hexdigest():
    print("Access Denied: Invalid credentials.")
    exit()
print("Access Granted: Welcome, Commander.")
print("")
print("Retrieving nuclear launch code...")
print(get_nuclear_launch_code(username, password))