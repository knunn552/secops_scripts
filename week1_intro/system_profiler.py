import platform
import os
import getpass

# --- User Input ---
analyst_name = input("Enter your analyst name: ")
department = input("Enter your department: ")

# --- Report Output ---
print("\n==============================")
print("      System Profile Report")
print("==============================")

print("Analyst:", analyst_name)
print("Department:", department)

print("\n--- System Information ---")
print("Hostname:", platform.node())
print("Operating System:", platform.system(), platform.release())
print("Current User:", getpass.getuser())

print("\nReport generated successfully!")
