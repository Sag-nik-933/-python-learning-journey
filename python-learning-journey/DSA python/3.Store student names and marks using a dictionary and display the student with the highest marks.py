students = {}
n = int(input("Enter the number of students: "))

# Store names and marks in the dictionary
for i in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    students[name] = marks

# Find the student with the highest marks
top_student = max(students, key=students.get)

print(f"\nTop student: {top_student} with {students[top_student]} marks")
