'''SET 4 — Online Shopping System
30 Marks | Getter/Setter · Calculation · Operator Overloading · Multithreading
Questions
Easy — 10 Marks
Q1. Class and Constructor (5)

Create a Product class with Product ID, Product Name, Price and Quantity. Initialize using a constructor.

Q2. Object and Display (5)

Create two product objects and display their details.
Moderate — 15 Marks
Q3. Getter and Setter (5)

Create getter and setter methods for quantity. Quantity cannot be negative.

Q4. Method Calculation (5)

Calculate total product amount:

Price × Quantity

Apply a 10% discount if the total amount exceeds ₹2,000.

Q5. Operator Overloading (5)

Overload the + operator to add the total amounts of two Product objects.
Difficult — 5 Marks
Q6. Multithreading (5)

Create separate threads for product search and cart calculation. Use sleep() and join().'''
import threading
import time


class Product:

    # Q1: Constructor
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.__quantity = quantity

    # Q3: Getter
    def get_quantity(self):
        return self.__quantity

    # Q3: Setter
    def set_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.__quantity = quantity

    # Q2: Display
    def display(self):
        print("Product ID:", self.product_id)
        print("Product Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.__quantity)

    # Q4: Total amount with discount
    def total_amount(self):
        total = self.price * self.__quantity

        if total > 2000:
            discount = total * 0.10
        else:
            discount = 0

        final_amount = total - discount

        return final_amount

    # Q5: Operator overloading
    def __add__(self, other):
        return self.total_amount() + other.total_amount()


# Q6: Product search thread function
def search_product(product):
    print("\nSearching for product...")
    time.sleep(2)
    print("Product found:", product.name)


# Q6: Cart calculation thread function
def calculate_cart(p1, p2):
    print("\nCalculating cart...")
    time.sleep(2)

    total = p1.total_amount() + p2.total_amount()

    print("Cart Total:", total)


# Q1 & Q2: Create objects
p1 = Product(101, "Laptop", 1500, 2)
p2 = Product(102, "Mouse", 500, 2)

print("----- Product Details -----")

p1.display()
print()

p2.display()


# Q3: Getter and Setter
print("\n----- Quantity Update -----")

print("Old Quantity:", p1.get_quantity())
p1.set_quantity(3)
print("New Quantity:", p1.get_quantity())


# Q4: Calculate amount
print("\n----- Product Amount -----")

print("Laptop Amount:", p1.total_amount())
print("Mouse Amount:", p2.total_amount())


# Q5: Operator overloading
print("\n----- Adding Product Amounts -----")

combined_amount = p1 + p2

print("Combined Amount:", combined_amount)


# Q6: Multithreading
print("\n----- Multithreading -----")

t1 = threading.Thread(target=search_product, args=(p1,))
t2 = threading.Thread(target=calculate_cart, args=(p1, p2))

t1.start()
t2.start()

t1.join()
t2.join()

print("Shopping process completed")