from datetime import datetime

analyst_name = input("Enter your name: ")
department = input("Enter your department: ")
hostname = input("Enter system hostname: ")
criticality = input("Enter system criticality (low/medium/high): ")
risk_score = int(input("Enter risk score (1–10): "))


print("\n===============================")
print("  Cyber Defense - Asset Report")
print("===============================")
print(f"Analyst: {analyst_name}")
print(f"Department: {department}")
print(f"Hostname: {hostname}")
print(f"Criticality: {criticality}")
print(f"Risk Score: {risk_score}")
print("Risk Assessment: High-Risk Asset – prioritize review.")
print(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

assets = []
assets.append({"hostname": hostname, "risk": risk_score})
print(f"\033[31m{assets}\033[0m")


# print("\033[31mThis text will be red.\033[0m")