
# Problem 9: Electricity Bill with Progressive Tiers

# (a) Create the electricity_bill() function
def electricity_bill(kwh):

    # Check for negative consumption
    if kwh < 0:
        return None

    # Calculate electricity consumption in each tier
    tier1 = min(max(kwh, 0), 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)

    # Calculate the electricity charge
    cost = (tier1 * 480) + (tier2 * 610) + (tier3 * 730)

    # Add service fee
    total = cost + 2000

    # Add 10% VAT
    bill = total * 1.10

    # Return the final bill rounded to a whole number
    return round(bill)


# (b) Print a table for different electricity consumptions
print("Electricity Bill Table")
print("-" * 55)

for kwh in [0, 35, 50, 120, 200, 350]:

    bill = electricity_bill(kwh)
    usd = bill / 4100

    print(f"{kwh} kWh -> {bill:,} riel (≈ {usd:.2f} USD)")


# (c) Ask the user for monthly consumption
print("\nCalculate Your Monthly Electricity Bill")

consumption = float(input("Enter your electricity consumption (kWh): "))

bill = electricity_bill(consumption)

if bill is None:
    print("Invalid input! Consumption cannot be negative.")
else:
    usd = bill / 4100
    print(f"Your electricity bill: {bill:,} riel")
    print(f"Your bill in USD: {usd:.2f} USD")
