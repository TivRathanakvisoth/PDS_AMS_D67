score = 80
score += 10
print(score)

score -= 5
print(score)

score *= 2
print(score)

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)
print(a is c)
print(a is not c)

students = ["Visoth", "Dara", "Sokha"]

print("Visoth" in students)
print("Ronaldo" not in students)

score = 75

result = "Pass" if score >= 50 else "Fail"

print(result)

result = 2 + 3 * 4
print(result)

result = (2 + 3) * 4
print(result)

result = 10 - 5 - 2
print(result)


student = {
    "name": "Visoth",
    "score": 80
}

# Update object data
student["score"] += 10

# Check membership
print("name" in student)
print("age" in student)

# Conditional expression
result = "Pass" if student["score"] >= 50 else "Fail"

# Evaluate an expression
total = 2 + 3 * 4

print("Student:", student["name"])
print("Score:", student["score"])
print("Result:", result)
print("Total:", total)


score = 85

if score >= 50:
    print("Student passed!")



score = 40

if score >= 50:
    print("Pass")
else:
    print("Fail")

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)






name = "Visoth"
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 50:
    grade = "D"
else:
    grade = "F"

if score >= 50:
    status = "Pass"
else:
    status = "Fail"

print("Student:", name)
print("Score:", score)
print("Grade:", grade)
print("Status:", status)



score = 78
attendance = 90

if score >= 50:
    if attendance >= 75:
        print("Passed")
    else:
        print("Passed the exam, but Ke ot mk vinh te")
else:
    print("Failed")



grade = "B"

if grade == "A":
    print("Excellent")
elif grade == "B":
    print("Good")
elif grade == "C":
    print("Fair")
else:
    print("Invalid grade")



grade = "B"

match grade:
    case "A":
        print("Excellent")
    case "B":
        print("Good")
    case "C":
        print("Fair")
    case _:
        print("Invalid grade")




score = 65
result = "Pass" if score >= 50 else "Fail"
print(result)   # Pass


print("_____+--------")



    

count = 1
while count <= 5:
    print("Count:", count)
    count += 1



for i in range(1, 6):
    print(i)

for name in ["Ana", "Ben", "Chea"]:
    print("Hello", name)