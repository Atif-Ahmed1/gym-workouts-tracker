print("Welcome to the Gym Daily Minutes Tracker")
minutes_input = input("\nHow many minutes did you work out today? ")
print("You entered:", minutes_input)
minutes_today = float(minutes_input)

weekly_minutes = minutes_today * 7
monthly_minutes = minutes_today * 30

print("Projected weekly minutes:", weekly_minutes)
print("Projected monthly minutes:", monthly_minutes)