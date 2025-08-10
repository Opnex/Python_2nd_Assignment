# TASK 12. 
# Simulated USSD Menu Interaction
# - You are to design a mock USSD interface for a mobile service.
# - Requirements:
# 1. When the user runs the program, display a welcome screen with a Nigerian context greeting.
# 2. Ask the user to "dial" a USSD code (e.g., *123#) and store it in a variable.
# 3. Print a menu with at least 3 options (e.g., "Check Balance", "Buy Airtime", "Buy Data") using newline escape sequences `(\n)` for formatting.
# 4. Ask the user to choose an option (1, 2, or 3) and store their choice in a variable.
# 5. Use f-strings and/or concatenation to display a confirmation message showing the selected option.
# 6. Ask for an amount (if applicable) and store it as a number using type casting.
# 7. Display a final message summarizing the transaction.

print("Welcome to Opnex Mobile Services!\n"
      "Please dial the USSD code to access our services.\n"
      "Dial: *123#\n")
ussd_code = input("Please enter the USSD code you dialed: ")
print("Menu Options:\n"
      "1. Check Balance\n"
      "2. Buy Airtime\n"
      "3. Buy Data\n")
option = input("Please choose an option (1, 2, or 3): ")
if option == '1':
    print(f"You have selected option {option}: Check Balance.")
    print("Your current balance is: 5,000 Naira.")
elif option == '2':
    amount = float(input("Please enter the amount of airtime you want to buy (in Naira): "))
    print(f"You have selected option {option}: Buy Airtime.")
    print(f"Transaction successful! You have purchased {amount:,.2f} Naira worth of airtime.")
elif option == '3':
    amount = float(input("Please enter the amount of data you want to buy (in Naira): "))
    print(f"You have selected option {option}: Buy Data.")
    print(f"Transaction successful! You have purchased {amount:,.2f} Naira worth of data.")
else:
    print("Invalid option selected. Please try again.")
print("Thank you for using Opnex Mobile Services!\n"
      "Have a great day!")
