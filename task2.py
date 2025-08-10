# Taks 2. 
# Price Display with Type Casting
# - Ask the user for the price of garri per paint in naira (as a string) and convert it to float.
# - Display it with a message showing the amount in naira and kobo using print().

price_str = input(" Please enter the price of garri per paint in niara: ")
price_float = float(price_str)
naira = int(price_float)
kobo = int((price_float - naira) * 100)
print(f" The price of garri per paint is {naira} naira and {kobo} kobo. \n Thank you for your quick response!")