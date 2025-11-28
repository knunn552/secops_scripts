# Week 2 – Working with Variables
# Author: <Your Name>

analyst_name = "Kyle"
system_name = "workstation-01"
criticality = "high"

print("Analyst:", analyst_name)
print("System:", system_name)
print("Criticality Level:", criticality)

# The above information could represent the user of a computer and the criticality of the server that is being assessed
# analyst_name = input("Enter your name: ")
# system_name = input("Enter system hostname: ")
# criticality = input("Enter system criticality (low, medium, high): ")

# print("\n--- Asset Information ---")
# print("Analyst:", analyst_name)
# print("System:", system_name)
# print("Criticality:", criticality)

risk_score = input("Enter a risk score (1-10): ")
print("Risk score entered:", risk_score)
print("Data type of risk_score:", type(risk_score))

risk_score = int(risk_score)
print("Numeric risk score:", risk_score)
print("Data type now:", type(risk_score))

if risk_score >= 8:
    print("[*] High-Risk Asset – prioritize review.")
elif risk_score >= 5:
    print("[!] Medium-Risk Asset – monitor closely.")
else:
    print("[+] Low-Risk Asset – standard monitoring.")