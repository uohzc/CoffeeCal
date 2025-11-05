price = float(input("Enter coffee price: $"))
cups = int(input("Enter cups per coffee day: "))
coffee_days = int(input("Enter coffee days per week: "))
daily_cost = price * cups
weekly_cost = daily_cost * coffee_days
monthly_cups = cups * coffee_days * 4
print(f"\nDaily spending: ${daily_cost:.2f}")
print(f"Total for {days} days: ${total_cost:.2f}")
print(f"Projected monthly cost: ${monthly_cost:.2f}")
print(f"That's {monthly_cups} cups per month!")
