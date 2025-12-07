
import hashlib
launch_code = input("Enter the launch code: ")
if  hashlib.md5(f"{launch_code}".encode()).hexdigest() != "d285e7715a4d7ea46b41a375673cb2f1":
    print("Invalid launch code.")
    exit()
print("Nuclear launch sequence stopped.")