# Check file information

import os

filename = input("Enter file name: ")

if os.path.exists(filename):
    print("File Exists")
    print("File Size:", os.path.getsize(filename), "bytes")
else:
    print("File Not Found")