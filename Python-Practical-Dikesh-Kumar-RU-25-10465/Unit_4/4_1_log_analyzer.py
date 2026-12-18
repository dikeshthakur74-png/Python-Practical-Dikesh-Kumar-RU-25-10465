# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

sample_logs = [
    "2026-01-01 09:00:00 INFO Server started successfully",
    "2026-01-01 09:01:00 INFO User login successful",
    "2026-01-01 09:02:00 WARNING Disk space getting low",
    "2026-01-01 09:03:00 ERROR Database connection failed",
    "2026-01-01 09:04:00 INFO Request processed",
    "2026-01-01 09:05:00 INFO User logout successful",
    "2026-01-01 09:06:00 WARNING High memory usage detected",
    "2026-01-01 09:07:00 ERROR File not found",
    "2026-01-01 09:08:00 INFO Backup started",
    "2026-01-01 09:09:00 INFO Backup completed",
    "2026-01-01 09:10:00 WARNING CPU usage high",
    "2026-01-01 09:11:00 ERROR Network connection lost",
    "2026-01-01 09:12:00 INFO New request received",
    "2026-01-01 09:13:00 INFO Request processed successfully",
    "2026-01-01 09:14:00 WARNING Retry attempt started",
    "2026-01-01 09:15:00 ERROR Authentication failed",
    "2026-01-01 09:16:00 INFO Cache cleared",
    "2026-01-01 09:17:00 INFO Server health check passed",
    "2026-01-01 09:18:00 WARNING Slow response detected",
    "2026-01-01 09:19:00 ERROR Service unavailable",
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\\n".join(sample_logs))

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {level: 0 for level in ("INFO", "WARNING", "ERROR")}
all_words = []
for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1
    all_words.extend(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(all_words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    "Severity counts: " + str(severity),
    "Top 5 frequent words: " + str(Counter(all_words).most_common(5)),
]
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\\n")

print("\\n".join(report))
print("Created server.log, report.txt and audit.txt")
