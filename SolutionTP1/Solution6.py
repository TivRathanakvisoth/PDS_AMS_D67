# (a) Leap year check with ONE boolean expression
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


# (b) Days in a month
def days_in_month(month, year):
    if month < 1 or month > 12:
        return None
    if month == 2:
        return 29 if is_leap(year) else 28
    if month in (4, 6, 9, 11):   # the 30-day months
        return 30
    return 31                    # all the others


# (c) Print whether each year is leap
for y in (1900, 2000, 2024, 2026):
    print(y, "leap" if is_leap(y) else "not leap")

print("Feb 2024:", days_in_month(2, 2024),
      "| Feb 2026:", days_in_month(2, 2026),
      "| Apr:", days_in_month(4, 2026),
      "| month 13:", days_in_month(13, 2026))

# (d) Count leap years from 2000 to 2100
count = 0
for y in range(2000, 2101):      # 2101 so that 2100 is included
    if is_leap(y):
        count += 1
print("Leap years from 2000 to 2100:", count)




# ---------------------------------------------------------------------------
# Problem 6 (Medium) · Leap years and days in a month
# ---------------------------------------------------------------------------
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
def days_in_month(month, year):
    if month < 1 or month > 12:
        return None
    if month == 2:
        return 29 if is_leap(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31
print()
for y in [1900, 2000, 2024, 2026]:
    print(y, "leap" if is_leap(y) else "not leap")
print("Feb 2024", days_in_month(2, 2024), "| Feb 2026", days_in_month(2, 2026), "| Apr:", days_in_month(4, 2026), "| month 13:", days_in_month(13, 2026))

leap_count = 0
for y in range(2000, 2101):
    if is_leap(y):
        leap_count += 1
print("Leap years from 2000 to 2100:", leap_count)