# Task 5. 
# Daily Market Report
# Ask the user to input:
# - Market name
# - Number of traders
# - Daily revenue in naira
# - Display the result using f-string formatting with commas for thousands separator.

market_name = input(" Please enter the market name: ")
num_traders = int(input(" Please enter the number of traders: "))
daily_revenue = float(input(" Please enter the daily revenue in naira: "))
print(f"Market Name: {market_name}\n"
      f"Number of Traders: {num_traders}\n"
      f"Daily Revenue: {daily_revenue:,.2f} Naira\n"
      "Thank you for providing the market details!")