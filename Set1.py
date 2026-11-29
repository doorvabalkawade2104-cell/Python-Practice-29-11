'''
SET 1 — Library Management System
30 Marks | Class · Getter/Setter · Discount · Exceptions · Threading
Questions
Easy — 10 Marks
Q1. Class and Constructor (5)

Create a Book class with Book ID, Book Name, Author and Price. Initialize these using a constructor.

Q2. Object and Method Call (5)

Create two Book objects and display their details using a display method. Access at least one class member outside the class.
Moderate — 15 Marks
Q3. Getter and Setter (5)

Implement getter and setter methods for book price. The setter should not accept a negative price.

Q4. Method to Calculate Discount (5)

Calculate the discounted price:
- Price above ₹500 → 10% discount
- Otherwise → 5% discount
Q5. Exception Handling (5)

Handle invalid book price using try-except and raise.
Difficult — 5 Marks
Q6. Multithreading (5)

Create a thread for displaying a book report. Use sleep() inside the report generation method and join() in the main program.

'''
import threading
import time


class Book:

    # Q1: Constructor
    def __init__(self, book_id, book_name, author, price):
        self.__book_id = book_id
        self.__book_name = book_name
        self.__author = author
        self.__price = price

    # Q2: Display method
    def display(self):
        print("Book ID:", self.__book_id)
        print("Book Name:", self.__book_name)
        print("Author:", self.__author)
        print("Price:", self.__price)

    # Q3: Getter
    def get_price(self):
        return self.__price

    # Q3: Setter
    def set_price(self, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.__price = price

    # Q4: Discount calculation
    def calculate_discount(self):
        if self.__price > 500:
            discount = self.__price * 0.10
        else:
            discount = self.__price * 0.05

        final_price = self.__price - discount

        print("Original Price:", self.__price)
        print("Discount:", discount)
        print("Final Price:", final_price)

    # Q6: Book report
    def book_report(self):
        print("\nGenerating book report...")
        time.sleep(2)

        print("\n----- BOOK REPORT -----")
        self.display()
        print("----------------------")


# Q1 & Q2: Create objects
b1 = Book(101, "Python Programming", "John", 800)
b2 = Book(102, "Java Programming", "James", 400)

print("Book 1 Details:")
b1.display()

print("\nBook 2 Details:")
b2.display()

# Access member outside class using getter
print("\nBook 1 Price:", b1.get_price())

# Q3: Getter and Setter
print("\nGetter and Setter:")

print("Old Price:", b1.get_price())
b1.set_price(900)
print("New Price:", b1.get_price())

# Q4: Discount
print("\nDiscount Calculation:")
b1.calculate_discount()

# Q5: Exception handling
print("\nException Handling:")

try:
    b1.set_price(-100)
except ValueError as e:
    print("Error:", e)

# Q6: Multithreading
print("\nMultithreading:")

t1 = threading.Thread(target=b1.book_report)

t1.start()
t1.join()

print("Main program finished")