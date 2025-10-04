# Pay Calculator
def pay_calculator(regular_hours, hourly_wage, overtime_hours):
    """Calculate total pay including overtime.
    Total Pay = (Regular Hours * Hourly Wage) + (Overtime Hours * 1.5 * Hourly Wage)
    """
    total_pay = (regular_hours * hourly_wage) + (overtime_hours * 1.5 * hourly_wage)
    return total_pay
