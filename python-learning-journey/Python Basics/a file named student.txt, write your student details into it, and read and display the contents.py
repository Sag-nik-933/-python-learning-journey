# 1. Writing student details to student.txt
with open("student.txt", "w") as file:
    file.write("Name: Rahul Sharma\n")
    file.write("Roll Number: 101\n")
    file.write("Course: B.Tech Computer Science\n")
    file.write("Grade: A\n")

# 2. Reading and displaying the contents of student.txt
with open("student.txt", "r") as file:
    content = file.read()
    print("Student Details:")
    print(content)
