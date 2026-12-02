balance = 40000
atm_cash = {100: 50, 50: 20, 20: 300, 10: 0, 5: 200, 1: 10}
while True:
    text = input("Please input your withdraw amount: ")
    if not text.isdigit():
        print("Invalid input. Please enter a positive whole number")
        continue
    amount = int(text)
    if amount <= 0:
        print("Amount must be greater than 0dollar")
    elif amount > balance:
        print("Insufficient balance. Your balance is $" + str(balance))
    elif amount > sum(bill * count for bill, count in atm_cash.items()):
        print("sorry, this machine does not have enought cash.")
    else:
        break
remaining = amount
given = {}
for bill in sorted(atm_cash, reverse=True):
    count = min(remaining // bill, atm_cash[bill])
    if count > 0:
        given[bill] = count
        remaining -= count * bill

if remaining != 0:
    print("Transaction failed")
    print("The machine cannot make exactly $" + str(amount) + "with the bills it has")
else:
    balance -= amount
    for bill, count in given.items():
        atm_cash[bill] -= count

    print("Transaction Successful")
    print("You have received $ " + str(amount))
    for bill, count in given.items():
        print(str(count) + "of $" + str(bill) + "bill")
    print("Your remain balance is: $" + str(balance))
    print("Remaining in this machine: ")
    print("$100 - " + str(atm_cash[100]))
    print("$50 - " + str(atm_cash[50]))
    print("$20 bill cash:" + str(atm_cash[20]))
    print("$10 bill cash:" + str(atm_cash[10]))
    print("$5 bill cash:" + str(atm_cash[5]))
    print("$1 bill cash:" + str(atm_cash[1]))
        
        
        

