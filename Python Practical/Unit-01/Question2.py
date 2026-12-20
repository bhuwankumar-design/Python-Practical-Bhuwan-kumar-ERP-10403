# Q2: Immutable Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter details of student", i + 1)

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")

    marks = []
    for j in range(4):
        m = int(input("Enter marks of subject " + str(j + 1) + ": "))
        marks.append(m)

    students.append((roll, name, tuple(marks)))


students = tuple(students)

print("\n----- STUDENT RESULT -----")

results = []
subject_total = [0, 0, 0, 0]
pass_count = 0

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 33:
        grade = "D"
    else:
        grade = "F"

    print("\nRoll No:", roll)
    print("Name:", name)
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)

    if all(m >= 33 for m in marks):
        pass_count += 1

    for j in range(4):
        subject_total[j] += marks[j]

    results.append((name, percentage))

topper = max(results, key=lambda x: x[1])
lowest = min(results, key=lambda x: x[1])

print("\n----- CLASS RESULT -----")
print("Class Topper:", topper[0])
print("Highest Percentage:", topper[1], "%")

print("Lowest Scorer:", lowest[0])
print("Lowest Percentage:", lowest[1], "%")


print("\nSubject-wise Average:")

for j in range(4):
    avg = subject_total[j] / n
    print("Subject", j + 1, ":", avg)

print("\nStudents Passed in All Subjects:", pass_count)


ranked = tuple(
    name for name, percentage in
    sorted(results, key=lambda x: x[1], reverse=True)
)

print("\nRanked Student Names:", ranked)