# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 1 | Question: 1.3
# Student gradebook using nested tuples

students = []
n = int(input("Enter number of students: "))

for _ in range(n):
    roll = input("Roll number: ")
    name = input("Student name: ")
    marks = tuple(float(input(f"Marks in subject {i+1}: ")) for i in range(4))
    students.append((roll, name, marks))

students = tuple(students)
results = []

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = "A" if percentage >= 80 else "B" if percentage >= 70 else "C" if percentage >= 60 else "D" if percentage >= 40 else "F"
    results.append((name, total, percentage, grade))
    print(f"{roll} | {name} | Total: {total:.1f} | Percentage: {percentage:.2f}% | Grade: {grade}")

topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])
averages = tuple(sum(s[2][i] for s in students) / n for i in range(4))
passed_all = sum(all(mark >= 40 for mark in s[2]) for s in students)
ranking = tuple(x[0] for x in sorted(results, key=lambda x: x[2], reverse=True))

print("Class topper:", topper[0], "| Lowest scorer:", lowest[0])
print("Subject-wise averages:", averages)
print("Students passing all subjects:", passed_all)
print("Ranked names:", ranking)
