from datetime import datetime
print("=============")
print(" Linux log monitoring system ")
print("============")
print("log monitoring system started!")
print("\n Reading system logs ...\n")
try:
    with open("sample.log","r") as file:
        logs = file.readlines()
    print(" Total log entries:", len(logs))
    print("\n First 5 log entries:\n")
    for log in logs [:5]:
        print(log.strip())
except FileNotFoundError:
    print("Error: sample.log file not found!")
with open("sample.log", "r") as file:
    logs = file.readlines()
with open("test_failed.log", "r") as file:
    test_logs = file.readlines()
failed_attempts = 0
for log in test_logs:
    if "failed password" in log.lower()  or "invalid user" in log.lower():
        failed_attempts += 1
        print("Suspicious activity:" , log.strip())
print("Total failed login attempts:", failed_attempts)
failed_attempts = 0
ip_attempts = {}
threshold = 2

for log in test_logs:
    lower_log = log.lower()



    if "failed password" in lower_log or "invalid user" in lower_log:
        failed_attempts += 1


        if " from " in lower_log:
            ip = lower_log.split(" from ")[-1].split()[0]
            ip_attempts[ip] = ip_attempts.get(ip,0) + 1


print("\n failed attempts by IP address:")
for ip, count in ip_attempts.items():
    print(ip,":",count)
print("\n Repeated attack warnings:")

for ip, count in ip_attempts.items():
    if count >= threshold:
        if count >= 5:
            severity = "High"
        elif count >= 3:
            severity = "MEDIUM"
        else:
            severity = "LOW"
        print(datetime.now().strftime("[%Y-%m-%d %H:%M:%S]"), "WARNING:", ip, "has", count,"failed attempts! Severity:", severity)
report = open("security_report.txt","w")
report.write("report generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
report.write("LINUX INTRUSION DETECTION REPORT\n")
report.write("Total log entries:" + str(len(logs)) + "\n")
report.write("Total failed login attempts: " + str(failed_attempts) +"\n")
report.write("\nFailed attempts by IP address:\n")
for ip, count in ip_attempts.items():
    report.write(ip + ":" + str(count) + "\n")
report.write("\n Repeated attack warnings:\n")
for ip, count in ip_attempts.items():
    if count > threshold:
        if count >= 5:
            severity = "HIGH"
        elif count >= 3:
            severity = "MEDIUM"
        else:
            severity = "LOW"
        report.write("WARNING: " + ip + " has " + str(count) + " failed attempts! Severity: " + severity + "\n")
with open("alert.log", "a") as alert_file:
    for ip, count in ip_attempts.items():
        if count >= threshold:
            if count > 5:
                severity = "HIGH"
            elif count >= 3:
                severity = "MEDIUM"
            else:
                severity = "LOW"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            alert_file.write(f"[{timestamp}] ALERT: {ip} has {count} failed attempts! Severity: {severity}\n")
report.close()
