import math

# 1. middle value among three integers
def middle_of_three(a, b, c):

    numbers = [a, b, c]
    numbers.sort()
    return numbers[1]

print("Middle of (3, 7, 5):", middle_of_three(3, 7, 5))
print("Middle of (10, 2, 6):", middle_of_three(10, 2, 6))
print("Middle of (4, 4, 9):", middle_of_three(4, 4, 9))

# 2. calculator in Python using functions
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

def calculator():
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1/2/3/4): ")

    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))

    if choice == '1':
        print("Result:", add(x, y))
    elif choice == '2':
        print("Result:", subtract(x, y))
    elif choice == '3':
        print("Result:", multiply(x, y))
    elif choice == '4':
        print("Result:", divide(x, y))
    else:
        print("Invalid choice")

# 3. Function: given the two shorter sides of a right triangle, return the hypotenuse
def hypotenuse(a, b):

    return math.sqrt(a ** 2 + b ** 2)

print("\nHypotenuse of sides 3 and 4:", hypotenuse(3, 4))
print("Hypotenuse of sides 5 and 12:", hypotenuse(5, 12))

# 4. Rectangle problem
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def Perimeter(self):
        return 2 * (self.length + self.width)

    def Area(self):
        return self.length * self.width

    def display(self):
        print("\n--- Rectangle Details ---")
        print(f"Length   : {self.length}")
        print(f"Width    : {self.width}")
        print(f"Perimeter: {self.Perimeter()}")
        print(f"Area     : {self.Area()}")

rect1 = Rectangle(10, 5)
rect1.display()

# 5. Bank Account problem
class BankAccount:
    def __init__(self, accountNumber, name, balance):
        self.accountNumber = accountNumber  # numeric type
        self.name = name                    # string type
        self.balance = balance              # numeric type

    def Deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"\nDeposited {amount}. New balance: {self.balance}")
        else:
            print("\nDeposit amount must be positive")

    def Withdrawal(self, amount):
        if amount <= 0:
            print("\nWithdrawal amount must be positive")
        elif amount > self.balance:
            print("\nInsufficient balance")
        else:
            self.balance -= amount
            print(f"\nWithdrew {amount}. New balance: {self.balance}")

    def bankFees(self):
        fee = self.balance * 0.05
        self.balance -= fee
        print(f"\nBank fee of {fee} applied. New balance: {self.balance}")

    def display(self):
        print("\n--- Account Details ---")
        print(f"Account Number: {self.accountNumber}")
        print(f"Name          : {self.name}")
        print(f"Balance       : {self.balance}")

account1 = BankAccount(6547758788, "Ancy", 10000.0)
account1.display()
account1.Deposit(1000)
account1.Withdrawal(800)
account1.bankFees()
account1.display()