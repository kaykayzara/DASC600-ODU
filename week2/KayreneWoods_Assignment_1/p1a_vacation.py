import math

# Get user input
monthly_salary = float(input("Enter your monthly salary: "))
portion_saved = float(
    input("Enter the portion of your salary to save (as a decimal): "))
total_cost = float(input("Enter the total cost of your vacation: "))

# Calculate booking amount (30% of total cost)
booking_amount = 0.30 * total_cost

# Calculate monthly savings
monthly_savings = monthly_salary * portion_saved

# Calculate months needed (round UP using math.ceil)
months_needed = math.ceil(booking_amount / monthly_savings)

# Print results
print(f"Booking amount: ${booking_amount:.2f}")
print(f"Monthly savings: ${monthly_savings:.2f}")
print(f"Months needed to save for booking: {months_needed}")
