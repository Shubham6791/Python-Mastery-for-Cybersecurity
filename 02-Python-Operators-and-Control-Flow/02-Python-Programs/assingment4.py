sample_logs = [
    "2027-01-01 10:01:12 INFO User login succeeded",
    "2027-01-01 10:02:45 FAILED Authentication error for user admin",
    "2027-01-01 10:03:10 INFO File uploaded",
    "2027-01-01 10:04:01 FAILED Invalid password attempt",
    "2027-01-01 10:05:33 FAILED Connection timeout on port 443"
]

failed_count = 0

for entry in sample_logs:
    if "FAILED" in entry:
        failed_count += 1

print(f"Total FAILED events: {failed_count}")

if failed_count >= 3:
    print("ALERT: Threshold reached! At least 3 FAILED events detected.")

