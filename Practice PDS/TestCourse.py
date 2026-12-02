import pandas as pd

# Pass index directly into the Series constructor
ages = pd.Series(
    [21, 22, 20], 
    index=["Messi", "Ronaldo", "Neymar"]
)

print(ages["Messi"])  # Now this works!
print(ages + 1)
print(ages.mean(), ages.max())

data = {
    "name": ["Messi", "Ronaldo", "Neymar", "Mppape"],
    "age": [21, 23, 62, 41],
    "gpa": [3.2, 3.5, 3.6, 4.0]
}
df = pd.DataFrame(data)
print(df)







# ATM Withdrawal Simulation
# Programming for Data Science - TP Group Activity

# ---------- Default variables ----------
balance = 2490

# Bill denominations and how many of each the ATM holds
atm_cash = {100: 50, 50: 20, 20: 300, 10: 0, 5: 200, 1: 10}

# ---------- Step 1: ask the user for an amount ----------
while True:
    text = input("Please input your withdraw amount: ")

    # Validate: must be a whole number
    if not text.isdigit():
        print("Invalid input. Please enter a positive whole number.")
        continue

    amount = int(text)

    if amount <= 0:
        print("Amount must be greater than $0.")
    elif amount > balance:
        print("Insufficient balance. Your balance is $" + str(balance))
    elif amount > sum(bill * count for bill, count in atm_cash.items()):
        print("Sorry, this machine does not have enough cash.")
    else:
        break  # amount is acceptable

# ---------- Step 2: work out the bills (largest first) ----------
remaining = amount
given = {}  # bill -> how many we hand out

for bill in sorted(atm_cash, reverse=True):
    count = min(remaining // bill, atm_cash[bill])  # limited by stock
    if count > 0:
        given[bill] = count
        remaining -= count * bill

# ---------- Step 3: can we pay the exact amount? ----------
if remaining != 0:
    print("Transaction Failed!")
    print("The machine cannot make exactly $" + str(amount) + " with the bills it has.")
else:
    # Update the account and the machine
    balance -= amount
    for bill, count in given.items():
        atm_cash[bill] -= count

    # ---------- Step 4: print the receipt ----------
    print("Transaction Successful!")
    print("You have received $" + str(amount))
    for bill, count in given.items():
        print(str(count) + " of $" + str(bill) + " bill")
    print("Your remaining balance: $" + str(balance))
    print("Remaining in this machine:")
    print("$100 - " + str(atm_cash[100]))
    print("$50 - " + str(atm_cash[50]))
    print("$20 bill cash: " + str(atm_cash[20]))
    print("$10 bill cash: " + str(atm_cash[10]))
    print("$5 bill cash: " + str(atm_cash[5]))
    print("$1 bill cash: " + str(atm_cash[1]))