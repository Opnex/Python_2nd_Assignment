# TASK 11. 
# Nigerian Currency Converter (Very Advanced)
# - Ask for:
# - Amount in Naira (float)
# - Exchange rate to US Dollars (float)
# - Exchange rate to British Pounds (float)
# - Convert and print results with thousands separators and currency symbols, neatly aligned in a table-like format using escape sequences.

amount_naira = float(input("Please enter the amount in Naira: "))
exchange_rate_usd = float(input("Please enter the exchange rate to US Dollars: "))
exchange_rate_gbp = float(input("Please enter the exchange rate to British Pounds: "))
amount_usd = amount_naira / exchange_rate_usd
amount_gbp = amount_naira / exchange_rate_gbp
print("\nCurrency Conversion Results")
print("========================================")
print(f"| {'Amount in Naira':<20} | {amount_naira:,.2f} Naira |")
print(f"| {'Amount in USD':<20} | {amount_usd:,.2f} $ |")
print(f"| {'Amount in GBP':<20} | {amount_gbp:,.2f} £ |")
print("========================================")
print("Thank you for using our currency converter service!")
