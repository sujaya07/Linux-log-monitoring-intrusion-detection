
# Linux Log Monitoring and Intrusion Detection System

A Python-based **Linux Log Monitoring and Intrusion Detection System** developed using Kali Linux to detect failed login attempts, monitor suspicious authentication activities, and identify potential brute-force attacks through threshold-based detection.

## Project Overview

This project is a cybersecurity implementation that uses Python to analyze Linux authentication logs and identify potentially suspicious login activities.

The system monitors authentication logs, detects repeated failed login attempts, tracks suspicious IP addresses, and generates security alerts when login attempts exceed a predefined threshold.

## Project Objectives

- Understand Linux authentication log monitoring.
- Detect failed login attempts recorded in monitored logs.
- Identify potentially suspicious IP addresses.
- Implement threshold-based detection for repeated failed login attempts.
- Understand basic intrusion detection techniques.

## Technologies and Tools Used

- **Operating System:** Kali Linux
- **Programming Language:** Python 3
- **Log Source:** Linux Authentication Logs
- **Concepts:** Log Analysis, Intrusion Detection, Failed Login Monitoring, Threshold-Based Detection
- **Technique:** Regular Expressions

## Key Features

- **Linux Log Monitoring:** Reads and analyzes system authentication logs.
- **Failed Login Detection:** Identifies unsuccessful login attempts from authentication logs.
- **Suspicious IP Detection:** Identifies IP addresses associated with failed login activity.
- **Threshold-Based Alerts:** Generates security alerts when failed login attempts reach the configured threshold.
- **Security Event Analysis:** Displays detected suspicious authentication activities.

## How the System Works

1. Reads Linux authentication log entries.
2. Analyzes log data to identify failed login attempts.
3. Extracts and tracks suspicious IP addresses.
4. Counts repeated failed login attempts.
5. Compares the attempt count against a predefined threshold.
6. Displays security alerts when suspicious activity meets the configured condition.

## Project Screenshots

The following screenshots demonstrate the implementation, authentication log analysis, failed login detection, and security alert output.

### 1. Log Monitoring Script

![Log Monitoring Script](screenshots/log%201.png)

### 2. System Authentication Log

![System Authentication Log](screenshots/System%20authentication%20log.png)

### 3. Failed Login Attempt Detection

![Failed Login Detection](screenshots/failed%20login.png)

### 4. Security Alerts and Severity Detection

![Severity Alerts](screenshots/Severity%20alerts.png)

### 5. Python Source Code

**Code Part 1**

![Code Part 1](screenshots/code%20part%20-1.png)

**Code Part 2**

![Code Part 2](screenshots/code%20part%20-2.png)

## Future Enhancements

- Develop a graphical security monitoring dashboard.
- Implement real-time security alert notifications.
- Introduce advanced suspicious login activity analysis.

## Project Information

- **Project Name:** Linux Log Monitoring and Intrusion Detection System
- **Domain:** Cybersecurity
- **Project Category:** Python-Based Security Tool
- **Environment:** Kali Linux

## Author

**Sujaya Vijaykumar**

Cybersecurity Student | Aspiring Cybersecurity Professional

---

*This project was developed as a hands-on learning implementation to understand Linux log analysis, authentication monitoring, and basic intrusion detection techniques.*
