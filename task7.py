# TASK 7. 
# Mixing Data Types
# - Ask the user for:
# - Your age (integer)
# - Your height in meters (float)
# - Your name (string)
# - Print a sentence using f-string showing all details in one line, making sure you type-cast where necessary.

age = int(input(" Please enter your age: "))
height = float(input(" Please enter your height in meters: "))
name = input(" Please enter your name: ")
print(f"Hello {name}, you are {age} years old and your height is {height:.2f} meters.")
print("Thank you for sharing your details!")