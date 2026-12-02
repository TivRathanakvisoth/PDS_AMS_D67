# Step 1: Create one student as a tuple
student = ("Dara", 20, 3.45)
print("Name:", student[0])


# Step 2: Unpack the tuple
name, age, gpa = student
print(name, "is", age, "years old, GPA", gpa)


# Step 3: Make a list of four student tuples
students = [
    ("Dara", 20, 3.45),
    ("Sophea", 21, 3.92),
    ("Vibol", 19, 3.10),
    ("Malis", 22, 3.78)
]

for name, age, gpa in students:
    print(name, age, gpa)


# Step 4: Sort students by GPA, best first
ranking = sorted(students, key=lambda s: s[2], reverse=True)
print("Best student:", ranking[0][0])


# Step 5: Try to change the GPA inside the tuple
try:
    student[2] = 4.0
except TypeError as error:
    print("Error:", error)


def factorial(n, depth=0):
    indent = "  " * depth
    print(f"{indent}factorial({n}) called")
    if n <= 1:
        print(f"{indent}base case -> return 1")
        return 1
    result = n * factorial(n - 1, depth + 1)
    print(f"{indent}factorial({n}) returns {result}")
    return result

factorial(4)