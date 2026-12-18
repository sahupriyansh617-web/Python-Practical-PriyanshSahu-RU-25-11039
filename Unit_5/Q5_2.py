# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

students = [f"Student{i:02d}" for i in range(1, 26)]
data = {
    "Student": students,
    "Math": [88,76,91,65,72,84,95,59,78,86,69,93,81,74,90,62,83,77,96,71,85,68,89,79,92],
    "Science": [82,71,94,60,75,88,97,64,80,85,73,91,79,78,89,66,86,74,95,70,83,69,92,77,90],
    "English": [79,82,88,67,70,91,93,61,84,87,72,95,80,76,90,65,85,78,96,73,89,68,92,81,94],
    "Computer": [95,88,98,72,81,92,99,68,87,94,76,97,85,80,96,70,91,83,100,78,93,74,98,86,97],
    "AIML": [90,84,96,69,78,89,98,63,85,91,74,94,82,79,95,67,88,80,99,75,92,71,97,84,96]
}
df = pd.DataFrame(data)
subjects = ["Math", "Science", "English", "Computer", "AIML"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
distribution = df["Grade"].value_counts().sort_index()

ranked = df.sort_values("Percentage", ascending=False)
top_avg = ranked.head(12)[subjects].mean()
other_avg = ranked.iloc[12:][subjects].mean()

plt.figure(figsize=(10, 6))
x = range(len(subjects))
width = 0.36
bars_top = plt.bar([i - width/2 for i in x], top_avg, width, label="Top 12 Students")
bars_other = plt.bar([i + width/2 for i in x], other_avg, width, label="Remaining 13 Students")
plt.xticks(list(x), subjects)
plt.title("Grouped Subject Average Marks")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", alpha=0.3)
plt.legend()
for bars in (bars_top, bars_other):
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height()+1,
                 f"{bar.get_height():.1f}", ha="center", fontsize=8)
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

plt.figure(figsize=(7, 7))
explode = [0.1 if value == distribution.max() else 0 for value in distribution.values]
plt.pie(distribution.values, labels=distribution.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(distribution.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("Subject averages:\n", averages)
print("\nGrade distribution:\n", distribution)
print("\nSaved subject_averages.png, grade_distribution.png and percentage_histogram.png")
