'''SET 3 — Student Result Processing System
30 Marks | Getter/Setter · Grades · Filter/Map · Module Function
Questions
Easy — 10 Marks
Q1. Class and Constructor (5)

Create a Student class with Roll Number, Name, Python Marks and Java Marks. Initialize these using a constructor.

Q2. Object and Display Method (5)

Create three Student objects and display their information.
Moderate — 15 Marks
Q3. Getter and Setter (5)

Implement getter and setter for Python marks. Marks should be between 0 and 100. Invalid marks should raise an exception.

Q4. Grade Calculation (5)

Create methods to calculate total, percentage and grade.
Percentage	Grade
90 and above	A
75 and above	B
60 and above	C
40 and above	D
Below 40	Fail

Q5. Functional Programming (5)

Use filter() to select students who passed and map() to display their names in uppercase.
Difficult — 5 Marks
Q6. Module (5)

Create a grade.py module containing a function to calculate grades. Import it into main.py and use it.'''

class Student:

    # Q1: Constructor
    def __init__(self, roll_no, name, python_marks, java_marks):
        self.roll_no = roll_no
        self.name = name
        self.__python_marks = python_marks
        self.java_marks = java_marks

    # Q3: Getter
    def get_python_marks(self):
        return self.__python_marks

    # Q3: Setter
    def set_python_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__python_marks = marks

    # Q2: Display
    def display(self):
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Python Marks:", self.__python_marks)
        print("Java Marks:", self.java_marks)

    # Q4: Total
    def total(self):
        return self.__python_marks + self.java_marks

    # Q4: Percentage
    def percentage(self):
        return (self.total() / 200) * 100

    # Q4: Grade
    def grade(self):
        per = self.percentage()

        if per >= 90:
            return "A"
        elif per >= 75:
            return "B"
        elif per >= 60:
            return "C"
        elif per >= 40:
            return "D"
        else:
            return "Fail"


# Q1 & Q2: Create three objects
s1 = Student(1, "Amit", 85, 90)
s2 = Student(2, "Neha", 35, 45)
s3 = Student(3, "Rahul", 95, 92)

students = [s1, s2, s3]

# Display details
print("----- Student Details -----")

for s in students:
    s.display()
    print("Total:", s.total())
    print("Percentage:", s.percentage(), "%")
    print("Grade:", s.grade())
    print("--------------------------")


# Q3: Getter and Setter
print("\n----- Getter and Setter -----")

print("Old Python Marks:", s1.get_python_marks())

s1.set_python_marks(95)

print("Updated Python Marks:", s1.get_python_marks())

# Invalid marks
try:
    s1.set_python_marks(150)
except ValueError as e:
    print("Error:", e)


# Q4: Grade Calculation
print("\n----- Result -----")

for s in students:
    print(s.name)
    print("Total:", s.total())
    print("Percentage:", s.percentage(), "%")
    print("Grade:", s.grade())
    print()


# Q5: Filter passed students
passed_students = list(
    filter(lambda s: s.percentage() >= 40, students)
)

print("----- Passed Students -----")

for s in passed_students:
    print(s.name)


# Map uppercase names
upper_names = list(
    map(lambda s: s.name.upper(), passed_students)
)

print("\n----- Uppercase Names -----")
print(upper_names)


# Q6: Module function (temporarily in main.py)
def calculate_grade(percentage):

    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


print("\n----- Grade Using Function -----")

for s in students:
    print(s.name, ":", calculate_grade(s.percentage()))