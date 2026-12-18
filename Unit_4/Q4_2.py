# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

records = [
["ID","Name","Branch","Score","Status"],
[1,"Aarav","CSE",86,"Pass"],[2,"Diya","AIML",92,"Pass"],
[3,"Kabir","CSE",67,"Pass"],[4,"Meera","ECE",74,"Pass"],
[5,"Ishaan","AIML",39,"Fail"],[6,"Sara","CSE",81,"Pass"],
[7,"Reyansh","ECE",58,"Pass"],[8,"Anaya","AIML",95,"Pass"],
[9,"Vivaan","CSE",45,"Pass"],[10,"Aditi","ECE",33,"Fail"],
[11,"Arjun","AIML",77,"Pass"],[12,"Myra","CSE",88,"Pass"]
]
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(records)

with open("students.csv", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [row["Score"] for row in data]
groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])
summary = {
    "record_count": len(data),
    "mean_score": round(mean(scores), 2),
    "minimum_score": min(scores),
    "maximum_score": max(scores),
    "statistics_per_branch": {
        key: {
            "count": len(value),
            "mean": round(mean(value), 2),
            "minimum": min(value),
            "maximum": max(value)
        }
        for key, value in groups.items()
    }
}
cleaned = [row for row in data if row["Score"] >= 50]

with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump({"summary": summary, "records": cleaned}, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>" for r in cleaned)
with open("student_report.html", "w", encoding="utf-8") as file:
    file.write("<html><head><style>body{font-family:Arial}table{border-collapse:collapse}td,th{border:1px solid #777;padding:8px}th{background:#ddd}</style></head><body><h2>Student Report</h2><table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>" + html_rows + "</table></body></html>")

print("Summary:", summary)
print("Threshold filter: Score >= 50")
print("Created cleaned_students.json, cleaned_students.xml and student_report.html")
