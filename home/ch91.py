import os

try:
    with open("ch9.txt", "r") as f:
        c = f.read()
        if "Twinkel" in c:
            print("Found 'Twinkel' in the file.")
        else:
            print("'Twinkel' not found.")
except FileNotFoundError:
    print("❌ File not found. Please check the filename or location.")
