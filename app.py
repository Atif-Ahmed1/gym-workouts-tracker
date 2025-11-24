# Gym Daily Minutes Tracker
# Projects your weekly & monthly gym time

print("Welcome to the Gym Daily Minutes Tracker")
minutes_input = input("\nHow many minutes did you work out today? ")
print("You entered:", minutes_input)
try:
    minutes_today = float(minutes_input)

    weekly_minutes = minutes_today * 7
    monthly_minutes = minutes_today * 30
    weekly_hours = weekly_minutes / 60
    monthly_hours = monthly_minutes / 60

    print("\n" + "═" * 50)
    print("         YOUR GYM SUMMARY")
    print("═" * 50)
    print(f"Today's workout       : {minutes_today} minutes")
    print(f"Projected this week   : {weekly_minutes:.0f} minutes ({weekly_hours:.1f} hours)")
    print(f"Projected this month  : {monthly_minutes:.0f} minutes ({monthly_hours:.1f} hours)")
    print("═" * 50)

except ValueError:
    print("Error: Please enter a valid number (e.g., 45 or 60)")