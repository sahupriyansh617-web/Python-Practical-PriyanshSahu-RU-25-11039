# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
import re

sample = [
"2026-12-18 09:00:01 INFO Server started successfully",
"2026-12-18 09:01:12 INFO User login completed",
"2026-12-18 09:02:18 WARNING High memory usage detected",
"2026-12-18 09:03:22 ERROR Database connection failed",
"2026-12-18 09:04:05 INFO Request processed successfully",
"2026-12-18 09:05:10 INFO Cache refreshed",
"2026-12-18 09:06:15 WARNING Disk space is low",
"2026-12-18 09:07:20 ERROR Payment service timeout",
"2026-12-18 09:08:25 INFO User logout completed",
"2026-12-18 09:09:30 INFO Request processed successfully",
"2026-12-18 09:10:35 WARNING Slow response detected",
"2026-12-18 09:11:40 ERROR File not found",
"2026-12-18 09:12:45 INFO Backup completed",
"2026-12-18 09:13:50 INFO Server health check passed",
"2026-12-18 09:14:55 WARNING CPU usage is high",
"2026-12-18 09:16:00 ERROR Authentication failed",
"2026-12-18 09:17:05 INFO New session created",
"2026-12-18 09:18:10 INFO Request processed successfully",
"2026-12-18 09:19:15 WARNING Network latency detected",
"2026-12-18 09:20:20 ERROR Service unavailable"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
words = Counter()
for line in lines:
    for level in ("INFO", "WARNING", "ERROR"):
        if level in line:
            severity[level] += 1
    words.update(re.findall(r"[A-Za-z]{3,}", line.lower()))

characters = sum(len(line) for line in lines)
report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total characters: {characters}",
    f"Severity counts: {dict(severity)}",
    f"Top 5 words: {words.most_common(5)}"
]
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt")
