age = 20                 # int
gpa = 3.75               # float
is_enrolled = True       # bool
name = "Alice"           # str
print(type(age))         # <class 'int'>
print(type(gpa))         # <class 'float'>
print(type(is_enrolled)) # <class 'bool'>
print(type(name))        # <class 'str'>
print(age + 5, name.upper())   # 25 ALICE




names = ["Alice", "Bob", "Chan"] # list
names.append("Dara")
point = (10, 20)   # tuple (cannot be changed)
student = {"name": "Alice", "age": 20}  # dict
print(student["name"]) # Alice
unique_ages = {20, 21, 20, 22} # set removes duplicates
print(unique_ages) # {20, 21, 22}
class Student: # a class
    def __init__(self, name):
        self.name = name
s = Student("Alice") # s is an object (instance)
print(s.name) # Alice


########

# Integer literal
age = 18
# Float literal
price = 9.99   # String literal
name = "Visoth"   # Boolean literal
is_student = True
result = None   # None literal
print(age)
print(price)
print(name)
print(is_student)
print(result)




class Student:
    def introduce(self):
        name = "Visoth"
        print("Name:", name)

student = Student()
student.introduce()

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Visoth", 18)
student2 = Student("Dara", 19)

print(student1.name, student1.age)
print(student2.name, student2.age)


class Student:
    school_name = "ITC"

    def __init__(self, name):
        self.name = name

student1 = Student("Visoth")
student2 = Student("Dara")

print(student1.name, student1.school_name)
print(student2.name, student2.school_name)


class Student:
    school_name = "ITC"  # Class attribute
    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age    # Instance attribute
    def show_info(self):
        message = "Student Information"  # Local variable
        print(message)
        print("Name:", self.name)
        print("Age:", self.age)
        print("School:", Student.school_name)

student1 = Student("Visoth", 18)
student2 = Student("Dara", 19)

student1.show_info()
print()
student2.show_info()


class Student:
    def __init__(self):
        self.name = "Visoth"       # Public
        self._age = 18             # Non-public
        self.__score = 95          # Private

student = Student()

print(student.name)
print(student._age)
# print(student.__score)  # AttributeError


class BankAccount:
    def __init__(self):
        self.__balance = 1000

account = BankAccount()

# Access the mangled name
print(account._BankAccount__balance)

class BankAccount:
    @staticmethod
    def bank_name():
        return "ABC Bank"

print(BankAccount.bank_name())






class BankAccount:
    bank_name = "ABC Bank"

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

BankAccount.change_bank_name("XYZ Bank")
print(BankAccount.bank_name)



class BankAccount:
    bank_name = "ABC Bank"  # Class attribute
    def __init__(self, owner, balance):
        self.owner = owner
        self._account_type = "Savings"
        self.__balance = balance
    def show_balance(self):
        print("Balance:", self.__balance)
    @staticmethod
    def bank_info():
        print("Welcome to our bank!")

    @classmethod
    def change_bank_name(cls, name):
        cls.bank_name = name


account = BankAccount("Visoth", 1000)

print("Owner:", account.owner)
print("Account Type:", account._account_type)
account.show_balance()

BankAccount.bank_info()
BankAccount.change_bank_name("XYZ Bank")
print("Bank Name:", BankAccount.bank_name)


from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        return 3.14 * 5 * 5

circle = Circle()
print("Circle Area:", circle.area())

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def show_balance(self):
        print("Balance:", self.__balance)

account = BankAccount(1000)
account.deposit(500)
account.show_balance()



class Student:
    def __init__(self, score):
        self._score = score
    @property
    def score(self):
        return self._score
student = Student(95)
print(student.score)
from typing import final

class Animal:
    @final
    def sound(self):
        print("Animal sound")

animal = Animal()
animal.sound()



from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    def area(self):
        return 3.14 * self._radius ** 2

class Rectangle(Shape):
    def __init__(self, length, width):
        self._length = length
        self._width = width

    def area(self):
        return self._length * self._width

circle = Circle(5)
rectangle = Rectangle(4, 6)

print("Circle Radius:", circle.radius)
print("Circle Area:", circle.area())
print("Rectangle Area:", rectangle.area())


a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)



score = 85

print(score == 85)
print(score != 50)
print(score > 80)
print(score < 50)
print(score >= 85)
print(score <= 100)


a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)

score = 85
attendance = 90
print(score >= 50 and attendance >= 80)
print(score >= 90 or attendance >= 80)
print(not score < 50)

name = "Visoth"
math_score = 85
english_score = 80
attendance = 90

# Calculate total and average
total = math_score + english_score
average = total / 2

# Determine grade
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Check eligibility
eligible = average >= 50 and attendance >= 80

# Display results
print("Student:", name)
print("Total Score:", total)
print("Average:", average)
print("Grade:", grade)
print("Eligible:", eligible)




