def analyze_logs(file_name):
    total_failed = 0
    failed_by_ip = {}

    with open(file_name, "r") as log_file:
        for line in log_file:
            if "Failed password" in line:
                total_failed += 1
                words = line.split()
                ip = words[-1]

                if ip in failed_by_ip:
                    failed_by_ip[ip] += 1
                else:
                    failed_by_ip[ip] = 1

    print("\nLog Analysis Result")
    print("-------------------")
    print(f"Total Failed Login Attempts: {total_failed}\n")

    print("Failed Attempts by IP:")
    for ip, count in failed_by_ip.items():
        print(f"{ip} -> {count}")

    if failed_by_ip:
        suspicious_ip = max(failed_by_ip, key=failed_by_ip.get)
        print(f"\nMost Suspicious IP: {suspicious_ip} ({failed_by_ip[suspicious_ip]} attempts)")

    print("\nAlerts:")
    for ip, count in failed_by_ip.items():
        if count >= 3:
            print(f"[ALERT] Possible brute-force attack from {ip}")


if __name__ == "__main__":
    analyze_logs("auth.log")
