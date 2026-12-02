for i in range(1, 6):
    print(i)

for name in ["Ana", "Ben", "Chea"]:
    print("Hello", name)









for i in range(1, 8):
    if i == 3:
        continue      # skip 3
    if i == 6:
        break         # stop at 6
    print(i)          # prints 1, 2, 4, 5

def future_feature():
    pass              # to be implemented later


numbers = [4, 9, 15, 22, 30]
for n in numbers:
    if n > 20:
        print("First number above 20:", n)
        break


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

students = [
    Student("Ana", 85),
    Student("Ben", 72),
    Student("Chea", 90),
    Student("Dara", 60),
]

# 1. Iterate through student objects
for s in students:
    print(s.name, s.score)

# 2. Calculate the average
total = 0
for s in students:
    total += s.score
average = total / len(students)
print("Average score:", average)        # 76.75

# 3. Search for a student
search = input("Search name: ")
found = False
for s in students:
    if s.name.lower() == search.lower():
        print("Found:", s.name, s.score)
        found = True
        break                            # stop once found
if not found:
    print("Student not found")


















    