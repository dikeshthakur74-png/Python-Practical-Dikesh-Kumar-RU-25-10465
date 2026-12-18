# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

students = []
n = int(input("Number of students: "))

for i in range(n):
    print(f"\\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

# Convert to an immutable nested tuple after data entry.
students = tuple(students)

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

for roll, name, marks in students:  # tuple unpacking
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90: grade = "A"
    elif percentage >= 75: grade = "B"
    elif percentage >= 60: grade = "C"
    elif percentage >= 40: grade = "D"
    else: grade = "F"

    if all(mark >= 40 for mark in marks):
        passed_all += 1

    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    results.append((roll, name, total, percentage, grade))

print("\\n--- STUDENT REPORT ---")
for roll, name, total, percentage, grade in results:
    print(f"{roll:>8} | {name:<15} | Total: {total:6.1f} | {percentage:5.1f}% | Grade: {grade}")

ranked = tuple(item[1] for item in sorted(results, key=lambda x: x[3], reverse=True))
topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\\nTopper:", topper[1], f"({topper[3]:.1f}%)")
print("Lowest scorer:", lowest[1], f"({lowest[3]:.1f}%)")
print("Subject-wise averages:", [round(total / n, 2) for total in subject_totals])
print("Students passing all subjects:", passed_all)
print("Ranked tuple of names:", ranked)
