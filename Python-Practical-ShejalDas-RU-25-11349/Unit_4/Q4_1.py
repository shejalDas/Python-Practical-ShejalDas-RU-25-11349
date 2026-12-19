# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 4 | Question: 4.1
# Multi-file log analyzer and report generator
from datetime import datetime
from collections import Counter
import re

sample = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:01:00 WARNING High memory usage detected",
    "2026-12-19 09:02:00 ERROR Database connection failed",
    "2026-12-19 09:03:00 INFO User login successful",
    "2026-12-19 09:04:00 INFO Request received by server",
] * 4

with open("server.log", "w") as f:
    f.write("\n".join(sample) + "\n")

with open("server.log", "r") as f:
    lines = f.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []
for line in lines:
    for level in severity:
        if level in line: severity[level] += 1
    words.extend(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    f"Severity counts: {severity}",
    f"Top 5 words: {Counter(words).most_common(5)}"
]
with open("report.txt", "w") as f:
    f.write("\n".join(report))
with open("audit.txt", "a") as f:
    f.write("Executed at: " + datetime.now().isoformat() + "\n")
print("\n".join(report))
print("Files created: server.log, report.txt, audit.txt")
