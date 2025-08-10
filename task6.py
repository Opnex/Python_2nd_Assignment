# TASK 6. 
# Electricity Bill Formatter
# - Ask for:
# - Customer’s full name
# - Units consumed (kWh) – integer
# - Cost per unit – float
# - Calculate the total bill and print it in a neatly formatted receipt using escape sequences for line breaks.

customer_name = input("Please enter your full name: ")
units_consumed = int(input("Please enter the number of units consumed (kWh): "))
cost_per_unit = float(input("Please enter the cost per unit (in Naira): "))
total_bill = units_consumed * cost_per_unit

print(f"\nElectricity Bill Receipt\n"
        f"Customer Name: {customer_name}\n"
        f"Units Consumed: {units_consumed} kWh\n"
        f"Cost per Unit: {cost_per_unit:.2f} Naira\n"
        f"Total Bill: {total_bill:.2f} Naira\n"
        "Thank you for your payment!\n")