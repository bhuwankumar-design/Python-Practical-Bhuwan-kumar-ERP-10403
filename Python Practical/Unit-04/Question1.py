# Q1: Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter

with open("server.log", "w") as f:

    for i in range(20):
        f.write("2026-12-20 INFO Server started successfully\n")

        if i % 3 == 0:
            f.write("2026-12-20 WARNING Low memory available\n")

        if i % 4 == 0:
            f.write("2026-12-20 ERROR Connection failed\n")


with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()

total_lines = len(lines)
total_words = len(data.split())
total_chars = len(data)

info = 0
warning = 0
error = 0

for line in lines:

    if "INFO" in line:
        info += 1

    elif "WARNING" in line:
        warning += 1

    elif "ERROR" in line:
        error += 1


words = data.lower().split()
common = Counter(words).most_common(5)


with open("report.txt", "w") as f:

    f.write("SERVER LOG REPORT\n")
    f.write("-----------------\n")
    f.write("Total Lines: " + str(total_lines) + "\n")
    f.write("Total Words: " + str(total_words) + "\n")
    f.write("Total Characters: " + str(total_chars) + "\n")

    f.write("INFO: " + str(info) + "\n")
    f.write("WARNING: " + str(warning) + "\n")
    f.write("ERROR: " + str(error) + "\n")

    f.write("\nTop 5 Frequent Words:\n")

    for word, count in common:
        f.write(word + " : " + str(count) + "\n")


with open("audit.txt", "a") as f:
    f.write("Report Generated: " + str(datetime.now()) + "\n")

print("SERVER LOG REPORT")
print("-----------------")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_chars)

print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

print("\nTop 5 Frequent Words:")

for word, count in common:
    print(word, ":", count)

print("\nReport saved successfully!")