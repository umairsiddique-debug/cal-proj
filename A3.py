from typing import Any

from numpy import dtype, ndarray
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Student_Data_6500.xlsx")

subjects = ["Mathematics", "English", "Programming", "Statistics"]

df["count"] = df[subjects].count(axis=1)
df["average"] = df[subjects].mean(axis=1).round(1)
df.loc[df["count"] < 3, "average"] = None


# QUESTION 1



highest = 0

for i in range(1, 9):
    data = df[df["Semester"] == i]

    total = len(data)
    complete = len(data[data["count"] == 4])
    missing = len(data[data["count"] == 0])
    incomplete = total - complete - missing

    print("\nSemester", i)
    print("Complete:", complete)
    print("Incomplete:", incomplete)
    print("Missing:", missing)
    print("Complete Percentage:", round(complete / total * 100, 2))

    incomplete = total - complete - missing

    if incomplete > highest:
        highest = incomplete
        highest_semester = i

print("\nSemester with highest incomplete records:", highest_semester)


# QUESTION 2

print("\nQUESTION 2")

students = df[df["count"] == 4].copy()

students["Marks_Range"] = students[subjects].max(axis=1) - students[subjects].min(axis=1)

students = students[students["Marks_Range"] > 30]
students = students[students["Attendance"] >= 80]
students = students.sort_values("Marks_Range", ascending=False)

columns = ["Student_ID", "Name", "Department"] + subjects + ["Marks_Range"]

print(students[columns].head(15).to_string(index=False))


# QUESTION 3

print("\nQUESTION 3")

students = df.dropna(subset=["average", "Attendance"])

departments = df["Department"].dropna().unique()

highest = 0

for department in departments:
    data = students[students["Department"] == department]

    low_marks = data[data["average"] < 60]
    good_marks = data[data["average"] >= 60]

    high_risk = len(low_marks[low_marks["Attendance"] < 70])
    academic_risk = len(low_marks[low_marks["Attendance"] >= 70])
    attendance_risk = len(good_marks[good_marks["Attendance"] < 70])
    no_risk = len(good_marks[good_marks["Attendance"] >= 70])

    print("\nDepartment:", department)
    print("High Risk:", high_risk)
    print("Academic Risk:", academic_risk)
    print("Attendance Risk:", attendance_risk)
    print("No Risk:", no_risk)

    percentage = high_risk / len(data) * 100

    if percentage > highest:
        highest = percentage
        highest_department = department

print("\nDepartment with highest percentage of high risk students:", highest_department)


# QUESTION 4

print("\nQUESTION 4")

students = df.dropna(subset=["average", "Study_Hours"])

low = students[students["Study_Hours"] <= 3]
moderate = students[(students["Study_Hours"] >= 4) & (students["Study_Hours"] <= 6)]
high = students[students["Study_Hours"] >= 7]

names = ["Low", "Moderate", "High"]
groups = [low, moderate, high]
percentages = []

for i in range(3):
    data = groups[i]

    total = len(data)
    good_students = len(data[data["average"] >= 75])
    percentage = good_students / total * 100
    percentages.append(percentage)

    print("\nCategory:", names[i])
    print("Total Students:", total)
    print("Mean Average Marks:", round(data["average"].mean(), 2))
    print("Percentage of 75 or Above:", round(percentage, 2))
    print("Average Attendance:", round(data["Attendance"].mean(), 2))

plt.bar(names, percentages)
plt.title("Students Scoring at Least 75")
plt.xlabel("Study Hours")
plt.ylabel("Percentage")
plt.savefig("Study_Hours_Chart.png")
plt.show()


# QUESTION 5

print("\nQUESTION 5")

students = df.dropna(subset=["average", "Study_Hours", "Attendance"])

table = []
highest = -1

for department in departments:
    data = students[students["Department"] == department]

    study = data["Study_Hours"].corr(data["average"])
    attendance = data["Attendance"].corr(data["average"])

    table.append([department, round(study, 4), round(attendance, 4)])

    if study > highest:
        highest = study
        best_department = department

result = pd.DataFrame(table, columns=["Department", "Study_Hours", "Attendance"])

print(result.to_string(index=False))
print("\nStrongest positive study hours correlation:", best_department)

result.to_excel("Department_Correlation.xlsx", index=False)

