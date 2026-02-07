import math


def calculate_vacation_savings(monthly_salary, portion_saved, total_cost):
    """
    Calculate how many months needed to save for vacation booking.

    Parameters:
    monthly_salary: Monthly income
    portion_saved: Decimal portion of salary to save
    total_cost: Total vacation cost

    Returns:
    booking_amount, monthly_savings, months_needed
    """
    booking_amount = 0.30 * total_cost
    monthly_savings = monthly_salary * portion_saved
    months_needed = math.ceil(booking_amount / monthly_savings)

    return booking_amount, monthly_savings, months_needed


def main():
    # Get user input
    monthly_salary = float(input("Enter your monthly salary: "))
    portion_saved = float(
        input("Enter the portion of your salary to save (as a decimal): "))
    total_cost = float(input("Enter the total cost of your vacation: "))

    # Call function and unpack results
    booking_amount, monthly_savings, months_needed = calculate_vacation_savings(
        monthly_salary, portion_saved, total_cost
    )

    # Print results
    print(f"Booking amount: ${booking_amount:.2f}")
    print(f"Monthly savings: ${monthly_savings:.2f}")
    print(f"Months needed to save for booking: {months_needed}")


if __name__ == "__main__":
    main()
