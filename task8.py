# TASK 8. 
# Transport Fare Calculator
# - Ask for:
# - Distance in km (float)
# - Fare per km (float)
# - Calculate and display the total fare with two decimal places using `f"{value:.2f}"`.

distance = float(input("Please enter the distance in km: "))
fare_per_km = float(input("Please enter the fare per km in Naira: "))
total_fare = distance * fare_per_km
print(f"The total fare for {distance:.2f} km is {total_fare:.2f} Naira.")
print("Thank you for using our transport service!")
