import platform
import os
import getpass

# This is my first Python script
print("Hello, Analyst!")
print("Welcome to Python for Cybersecurity!")

# Week 1 - Python Basics
# Author: <Your Name>
# Purpose: Print some basic info about the system

analyst_name = "Jordan"
organization = "EvilCorp Cyber Defense"
print("Analyst:", analyst_name)
print("Organization:", organization)

analyst_name = input("Enter your name: ")
system_role = input("Enter this system's role (e.g., web server, workstation): ")

print("\n--- System Information ---")
print("Hostname:", platform.node())
print("Operating System:", platform.system(), platform.release())
print("Current User:", getpass.getuser()) # This is same as below.
print("Current User:", os.getlogin()) # This won't work in WSL terminal. Need to run in Windows

