# digit_sum: add up all the digits
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10      # grab the last digit and add it
        n = n // 10          # remove the last digit
    return total


# reverse_number: build the number backwards
def reverse_number(n):
    reversed_n = 0
    while n > 0:
        digit = n % 10                      # grab the last digit
        reversed_n = reversed_n * 10 + digit  # put it at the end of the new number
        n = n // 10                         # remove the last digit
    return reversed_n


# is_palindrome: same forwards and backwards
def is_palindrome(n):
    return n == reverse_number(n)


# (a) Test the three functions
for num in (2026, 12321, 9875):
    print(f"{num}: digit sum = {digit_sum(num)}, "
          f"reversed = {reverse_number(num)}, "
          f"palindrome = {is_palindrome(num)}")

# (b) Count palindromes from 10 to 999
count = 0
for num in range(10, 1000):    # 1000 so that 999 is included
    if is_palindrome(num):
        count += 1
print("Palindromes from 10 to 999:", count)










def digit_sum(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10    #mean n = n/10
    return total
def reverse_number(n):
    result = 0
    while n > 0:
        result = result * 10 + n % 10
        n //= 10
    return result
def is_palindrome(n):
    return n == reverse_number(n)
print()
for n in [2026, 12321, 9875]:
    print(f"{n}: digit sum = {digit_sum(n)}, reversed = {reverse_number(n)}," f"palindrome = {is_palindrome(n)}")
count = 0
for n in range(10, 1000):
    if is_palindrome(n):
        print("Palindromes from 10 to 999:", count)
