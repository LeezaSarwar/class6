import math
from datetime import datetime
import calendar

# Math examples
print("Square root of 16 is:", math.sqrt(16))
print("Factorial of 5 is:", math.factorial(5))
print("Pi value:", math.pi)

print("\n---\n")

# DateTime examples
now = datetime.now()
print("Current date and time:", now)
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)

print("\n---\n")

# Calendar example
year = 2025
month = 8
print(f"Calendar for {month}/{year}:\n")
print(calendar.month(year, month))
