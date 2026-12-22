'''SET 5 — Hospital Patient Management
30 Marks | Getter/Setter · Inheritance · Exceptions · Datetime
Questions
Easy — 10 Marks
Q1. Class and Constructor (5)

Create a Patient class with Patient ID, Patient Name, Age and Disease.

Q2. Object Creation (5)

Create two Patient objects and display their details.
Moderate — 15 Marks
Q3. Getter and Setter (5)

Implement getter and setter for age. Age must not be negative.

Q4. Inheritance (5)

Create an InPatient class inheriting from Patient.

Add:
- Room Number
- Number of Days
Calculate total bill at ₹2,000 per day.

Q5. Exception Handling (5)

Handle invalid age and number of days using exceptions.
Difficult — 5 Marks
Q6. Datetime (5)

Use datetime to store the admission date and calculate how many days have passed since admission.
Complete Answer — main.py'''

from datetime import datetime
from datetime import date


class Patient:

    # Q1: Constructor
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.__age = age
        self.disease = disease

    # Q3: Getter
    def get_age(self):
        return self.__age

    # Q3: Setter
    def set_age(self, age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.__age = age

    # Q2: Display
    def display(self):
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.__age)
        print("Disease:", self.disease)


# Q4: Inheritance
class InPatient(Patient):

    def __init__(
        self, patient_id, name, age, disease,
        room_number, days, admission_date
    ):
        super().__init__(patient_id, name, age, disease)

        self.room_number = room_number
        self.__days = days
        self.admission_date = admission_date

    # Getter for days
    def get_days(self):
        return self.__days

    # Setter for days
    def set_days(self, days):
        if days <= 0:
            raise ValueError("Days must be greater than zero")
        self.__days = days

    # Calculate bill
    def calculate_bill(self):
        return self.__days * 2000

    # Q6: Calculate days since admission
    def days_since_admission(self):
        today = date.today()
        difference = today - self.admission_date
        return difference.days

    # Display inpatient details
    def display(self):
        super().display()

        print("Room Number:", self.room_number)
        print("Number of Days:", self.__days)
        print("Admission Date:", self.admission_date)
        print("Total Bill:", self.calculate_bill())
        print("Days Since Admission:", self.days_since_admission())


# Q1 & Q2: Create Patient objects
p1 = Patient(101, "Amit", 25, "Fever")
p2 = Patient(102, "Neha", 30, "Cold")

print("----- Patient Details -----")

p1.display()
print()

p2.display()


# Q3: Getter and Setter
print("\n----- Age Update -----")

print("Old Age:", p1.get_age())
p1.set_age(26)
print("New Age:", p1.get_age())


# Q5: Exception handling for invalid age
print("\n----- Age Validation -----")

try:
    p1.set_age(-5)
except ValueError as e:
    print("Error:", e)


# Q4: InPatient object
print("\n----- InPatient Details -----")

admission_date = datetime(2026, 11, 20).date()

ip1 = InPatient(
    103,
    "Rahul",
    40,
    "Surgery",
    205,
    5,
    admission_date
)

ip1.display()


# Q5: Exception handling for invalid days
print("\n----- Days Validation -----")

try:
    ip1.set_days(-3)
except ValueError as e:
    print("Error:", e)


# Q6: Datetime
print("\n----- Admission Date Calculation -----")

print("Admission Date:", ip1.admission_date)
print("Today's Date:", date.today())
print("Days Passed:", ip1.days_since_admission())

