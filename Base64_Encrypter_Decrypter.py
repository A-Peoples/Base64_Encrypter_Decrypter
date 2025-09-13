import base64
from tkinter import Tk
root = Tk()
En = "U2tpbGxzIEZpcnN0"

d = base64.b64decode('U2tpbGxzIEZpcnN0')
print("**Base64 Encoder**\n")

check = 1
while check > 0:
    re_input = input("Do you want to encrypt or decrypt a message? (E/D): ")
    if (re_input == "D") or (re_input == "d"):
        d_string = input("Input encrypted message: ")
        new_str = base64.b64decode(d_string)
        print("\nNew Decrypted String: " + str(new_str))
    if (re_input == "e") or (re_input == "E"):
        e_string = input("Input decrypted message: ")
        new_str = base64.b64encode(e_string.encode("utf-8"))
        print("\nNew Encrypted String: " + str(new_str))
    copy_input = input("Do you want to add this to the copyboard? (Y/N): ")
    if (copy_input == "Y") or (copy_input == "y"):
        root.withdraw()
        root.clipboard_clear()
        root.clipboard_append(new_str)
        root.update()
