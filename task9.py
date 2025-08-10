# TASK 9.
# Nigerian Festival Info
# - Ask for:
# - Festival name (string)
# - Location (string)
# - Month held (string)
# - Display the info with quotation marks around the festival name using escape sequences `(\")`. -->

festival_name = input(" Please enter the name of the festival: ")
location = input(" Please enter the location of the festival: ")
month_held = input(" Please enter the month the festival is held: ")
print(f"The festival \"{festival_name}\" is held in {location} during the month of {month_held}.")
print("Thank you for sharing the festival information!")
