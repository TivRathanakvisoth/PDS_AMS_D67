#PartC
def safe_int(text):
    try:
        return int(float(text.strip()))
    except ValueError:
        return None
first = safe_int(input("Enter the first number: "))
second = safe_int(input("Enter the second number: "))

if first is None or second is None:
    print("OOP one of those was not a number")
else:
    print("The sum is:", first + second)