# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline: CSV to JSON, XML and HTML

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "IT", "Score": 72, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": 4, "Name": "Aman", "Branch": "ECE", "Score": 55, "Status": "Pass"},
    {"ID": 5, "Name": "Sara", "Branch": "IT", "Score": 39, "Status": "Fail"},
    {"ID": 6, "Name": "Mohan", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 7, "Name": "Ira", "Branch": "ECE", "Score": 83, "Status": "Pass"},
    {"ID": 8, "Name": "Dev", "Branch": "IT", "Score": 95, "Status": "Pass"},
    {"ID": 9, "Name": "Pooja", "Branch": "CSE", "Score": 48, "Status": "Pass"},
    {"ID": 10, "Name": "Jay", "Branch": "ECE", "Score": 76, "Status": "Pass"},
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

threshold = 50
cleaned = [row for row in data if row["Score"] >= threshold]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

summary = {}
for branch, scores in groups.items():
    summary[branch] = {
        "mean": round(statistics.mean(scores), 2),
        "min": min(scores), "max": max(scores), "count": len(scores)
    }

with open("students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "records": cleaned}, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html><html><head><meta charset="utf-8">
<title>Student Report</title><style>
body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #888;padding:8px;text-align:left}
th{background:#dce8f5}tr:nth-child(even){background:#f3f3f3}
</style></head><body><h2>Filtered Student Report</h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + html_rows + "</table></body></html>"
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("Summary by branch:", summary)
print(f"Records with score >= {threshold}: {len(cleaned)}")
print("Created students.csv, students.json, students.xml and students.html")
