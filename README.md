# Log File Analyzer (Failed Login Detector)

## Description
This project is a Python-based log file analyzer that detects failed login attempts from authentication logs. It helps identify suspicious IP addresses and possible brute-force attacks.

## Features
- Counts total failed login attempts
- Displays failed attempts per IP address
- Identifies the most suspicious IP
- Raises a basic alert for possible brute-force activity

## How It Works
The script reads a log file line by line and looks for failed login entries. It extracts IP addresses, counts repeated failures, and highlights suspicious behavior.

## Security Use Case
- Detects brute-force login attempts
- Helps SOC analysts monitor authentication logs
- Demonstrates basic SIEM-style detection logic

## Environment
- OS: Kali Linux
- Language: Python 3

## My Learning Experience
While working on this project, I learned how failed login attempts are detected using log analysis. I understood how repeated failures from the same IP can indicate a brute-force attack and how such logic is used in real-world SOC environments.
