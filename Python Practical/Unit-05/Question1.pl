# Q1: Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt


data = {
    'Name': ['Rahul', 'Aman', 'Rohit', 'Priya', 'Neha',
             'Ankit', 'Ravi', 'Simran', 'Karan', 'Pooja',
             'Vikas', 'Sneha', 'Ajay', 'Riya', 'Arun',
             'Kavita', 'Mohit', 'Anjali', 'Sumit', 'Nisha'],

    'Python': [85, 70, 60, 90, 75, 80, 55, 95, 65, 88,
               72, 68, 92, 78, 58, 82, 73, 89, 67, 96],

    'Java': [80, 75, 65, 95, 70, 85, 60, 90, 68, 82,
             78, 72, 88, 80, 62, 85, 76, 91, 70, 94],

    'DBMS': [90, 65, 70, 85, 80, 75, 58, 95, 72, 88,
             76, 69, 92, 83, 60, 86, 74, 90, 68, 98],

    'Math': [75, 80, 55, 90, 85, 70, 65, 95, 60, 82,
             74, 78, 88, 76, 62, 84, 72, 93, 68, 96],

    'English': [88, 72, 68, 95, 78, 82, 60, 92, 70, 85,
                75, 80, 90, 77, 65, 86, 74, 94, 69, 98]
}

df = pd.DataFrame(data)

subjects = ['Python', 'Java', 'DBMS', 'Math', 'English']

df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

def grade(per):
    if per >= 90:
        return 'A'
    elif per >= 75:
        return 'B'
    elif per >= 60:
        return 'C'
    elif per >= 33:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(grade)


print("STUDENT PERFORMANCE REPORT")
print(df)

average = df[subjects].mean()

print("\nSubject Average Marks:")
print(average)

plt.figure(figsize=(8, 5))

bars = plt.bar(subjects, average, label='Average Marks')

plt.bar_label(bars, fmt='%.2f')
plt.title("Average Marks of Subjects")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis='y')

plt.savefig("bar_chart.png", dpi=300)
plt.show()

plt.figure(figsize=(7, 5))

grade_count = df['Grade'].value_counts()
explode = [0.1] + [0] * (len(grade_count) - 1)

plt.pie(grade_count,
        labels=grade_count.index,
        autopct='%1.1f%%',
        explode=explode)

plt.title("Grade Distribution")
plt.legend(grade_count.index, title="Grades")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

plt.figure(figsize=(8, 5))

plt.hist(df['Percentage'], bins=5, label='Students')

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis='y')

plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully!")