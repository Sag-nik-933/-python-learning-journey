class Employee:

  def __init__(self, name, emp_id, basic_salary):
    self.name = name
    self.emp_id = emp_id
    self.basic_salary = basic_salary

  def calculate_annual_salary(self):
    return self.basic_salary * 12

  def display_details(self):
    print("\n--- Employee Details ---")
    print(f"Name          : {self.name}")
    print(f"Employee ID   : {self.emp_id}")
    print(f"Basic Salary  : {self.basic_salary:.2f}")
    print(f"Annual Salary : {self.calculate_annual_salary():.2f}")


# Taking user input for Employee 1
print("Enter details for Employee 1:")
name1 = input("Enter Name: ")
id1 = input("Enter Employee ID: ")
salary1 = float(input("Enter Basic Salary (Monthly): "))
emp1 = Employee(name1, id1, salary1)

# Taking user input for Employee 2
print("\nEnter details for Employee 2:")
name2 = input("Enter Name: ")
id2 = input("Enter Employee ID: ")
salary2 = float(input("Enter Basic Salary (Monthly): "))
emp2 = Employee(name2, id2, salary2)

# Displaying details for both employees
emp1.display_details()
emp2.display_details()
