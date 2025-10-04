# Employee Weekly Pay Calculator

# Import the pay_calculator function from mymodule_Hugo_I_Olivarez_Jr.py
from mymodule_Hugo_I_Olivarez_Jr import pay_calculator

# Welcome message
print("Welcome to Employee Weekly Pay Calculator!")

# Get user input for hourly wage, regular hours, and overtime hours
hourly_wage = float(input("Enter hourly wage: "))
regular_hours = float(input("Enter total regular hours: "))
overtime_hours = float(input("Enter total overtime hours: "))

# Calculate total pay using the imported function
Total_pay = pay_calculator(regular_hours, hourly_wage, overtime_hours)

# Display the total weekly pay
print(f"Total weekly pay: ${Total_pay:.2f}")
