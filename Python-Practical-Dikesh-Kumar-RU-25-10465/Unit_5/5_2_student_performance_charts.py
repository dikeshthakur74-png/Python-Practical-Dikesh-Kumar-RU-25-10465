# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

students = []
names = [f"Student_{i:02d}" for i in range(1, 21)]
for i, name in enumerate(names):
    students.append({
        "Name": name,
        "Math": 55 + (i * 7) % 46,
        "Science": 50 + (i * 9) % 51,
        "English": 60 + (i * 5) % 41,
        "Computer": 52 + (i * 11) % 49,
        "Economics": 48 + (i * 13) % 53,
    })

df = pd.DataFrame(students)
subjects = ["Math", "Science", "English", "Computer", "Economics"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().sort_index()

print("Subject averages:\\n", averages)
print("\\nGrade distribution:\\n", grade_counts)
print("\\nStudent results:\\n", df.to_string(index=False))
df.to_csv("student_performance.csv", index=False)

# 1. Bar chart: average marks in each subject.
plt.figure(figsize=(9, 5))
bars = plt.bar(averages.index, averages.values, label="Average marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# 2. Pie chart: grade distribution with largest slice exploded.
plt.figure(figsize=(7, 7))
explode = [0.1 if count == grade_counts.max() else 0 for count in grade_counts]
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# 3. Histogram: overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\\nSaved 3 charts and student_performance.csv")
