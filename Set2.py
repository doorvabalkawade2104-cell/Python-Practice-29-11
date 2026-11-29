'''SET 2 — Employee Payroll System
30 Marks | Getter/Setter · Inheritance · Static Method · Threading
Questions
Easy — 10 Marks
Q1. Class and Constructor (5)

Create an Employee class with Employee ID, Name, Department and Basic Salary. Initialize using a constructor.

Q2. Object Creation and Display (5)

Create two Employee objects and display their details using a method.
Moderate — 15 Marks
Q3. Getter and Setter (5)

Implement getter and setter methods for salary. Salary cannot be negative.

Q4. Inheritance (5)

Create a Manager class inheriting from Employee. Add bonus. Calculate total salary = Basic Salary + Bonus.

Q5. Static Method (5)

Create a static method to check whether an employee ID is valid (positive integer).
Difficult — 5 Marks
Q6. Threaded Payroll Report (5)

Create a thread that generates an employee salary report. Use sleep() and join().

Complete Answer — main.py '''

import threading
import time


class Employee:

    # Q1: Constructor
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.__salary = salary

    # Q3: Getter
    def get_salary(self):
        return self.__salary

    # Q3: Setter
    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = salary

    # Q2: Display
    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Basic Salary:", self.__salary)

    # Q5: Static method
    @staticmethod
    def validate_id(emp_id):
        return type(emp_id) == int and emp_id > 0


# Q4: Inheritance
class Manager(Employee):

    def __init__(self, emp_id, name, department, salary, bonus):
        super().__init__(emp_id, name, department, salary)
        self.bonus = bonus

    def total_salary(self):
        return self.get_salary() + self.bonus

    def display(self):
        super().display()
        print("Bonus:", self.bonus)
        print("Total Salary:", self.total_salary())


# Q6: Thread function
def generate_report(employee):
    print("\nGenerating salary report...")
    time.sleep(2)

    print("\n----- SALARY REPORT -----")
    employee.display()
    print("------------------------")


# Q1 & Q2: Create two objects
emp1 = Employee(101, "Amit", "IT", 30000)
emp2 = Employee(102, "Neha", "HR", 35000)

print("----- Employee Details -----")
emp1.display()

print()
emp2.display()

# Q3: Getter and Setter
print("\n----- Salary Update -----")

print("Current Salary:", emp1.get_salary())
emp1.set_salary(40000)
print("Updated Salary:", emp1.get_salary())

# Q4: Manager
print("\n----- Manager Details -----")

mgr = Manager(103, "Rahul", "Finance", 50000, 10000)
mgr.display()

# Q5: Static method
print("\n----- ID Validation -----")

print("ID 101:", Employee.validate_id(101))
print("ID -5:", Employee.validate_id(-5))
print("ID 10.5:", Employee.validate_id(10.5))

# Q6: Multithreading
print("\n----- Threaded Report -----")

t1 = threading.Thread(target=generate_report, args=(mgr,))

t1.start()
t1.join()

print("Report completed")