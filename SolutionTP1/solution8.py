# Problem 8: Flexible Functions - *args, **kwargs and lambda

# (a) Create describe() function using *args
def describe(*numbers, decimals=2, label="Data"):

    if len(numbers) == 0:
        print(f"{label}: no values")
        return None

    count = len(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    mean = sum(numbers) / count

    print(f"{label}:")
    print("Count:", count)
    print("Min:", round(minimum, decimals))
    print("Max:", round(maximum, decimals))
    print("Mean:", round(mean, decimals))

    return (count, minimum, maximum, mean)


# (b) Create make_tag() function using **kwargs
def make_tag(text, **style):

    attributes = " ".join(
        f'{key}="{value}"' for key, value in style.items()
    )

    return f"<span {attributes}>{text}</span>"


# (c) Create two lambda functions
square = lambda x: x ** 2

is_adult = lambda age: age >= 18


# Test the functions

# Part (a)
describe(12, 7, 30, 4)

describe(3.14159, 2.71828, decimals=3, label="Constants")

describe()


# Part (b)
print(make_tag("Hello", color="red", size=14))


# Part (c)
print(square(9), is_adult(17), is_adult(21))