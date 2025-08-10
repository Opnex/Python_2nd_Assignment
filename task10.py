# TASK 10.
# School Fees Breakdown
# - Ask for:
# - School name
# - Tuition fee (float)
# - Hostel fee (float)
# - Feeding fee (float)
# - Calculate the total and print it in receipt format with each fee on a new line.

school_name = input("Please enter the school name: ")
tuition_fee = float(input("Please enter the tuition fee (in Naira): "))
hostel_fee = float(input("Please enter the hostel fee (in Naira): "))
feeding_fee = float(input("Please enter the feeding fee (in Naira): "))
total_fee = tuition_fee + hostel_fee + feeding_fee

print(f"\nSchool Fees Breakdown for {school_name}\n"
        f"Tuition Fee: {tuition_fee:.2f} Naira\n"
        f"Hostel Fee: {hostel_fee:.2f} Naira\n"
        f"Feeding Fee: {feeding_fee:.2f} Naira\n"
        f"Total Fee: {total_fee:.2f} Naira\n"
        "Thank you for your payment!\n")