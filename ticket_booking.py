base_price = 15

number_of_tickets = int(input("How many tickets do you want to book? "))
ticket_count = 0
total_revenue = 0

for ticket_number in range(1, number_of_tickets + 1):
    print(f"\n========== TICKET {ticket_number} ==========")

    age = int(input("Enter your age: "))

    while age <= 0:
        print("Invalid age! Please enter a valid age.")
        age = int(input("Enter your age: "))

    seat_type = input("Enter seat type (Premium/Gold/Regular): ").strip().capitalize()

    while seat_type not in ['Premium', 'Gold', 'Regular']:
        print("Invalid seat type! Please try again.")
        seat_type = input("Enter seat type (Premium/Gold/Regular): ").strip().capitalize()

    show_time = input("Enter show time (Morning/Afternoon/Evening): ").strip().capitalize()

    while show_time not in ['Morning', 'Afternoon', 'Evening']:
        print("Invalid show time! Please try again.")
        show_time = input("Enter show time (Morning/Afternoon/Evening): ").strip().capitalize()

    member_input = input("Are you a member? (yes/no): ").strip().lower()

    while member_input not in ['yes', 'no']:
        print("Please enter yes or no.")
        member_input = input("Are you a member? (yes/no): ").strip().lower()

    is_member = member_input == "yes"

    weekend_input = input("Is the show on a weekend? (yes/no): ").strip().lower()

    while weekend_input not in ['yes', 'no']:
        print("Please enter yes or no.")
        weekend_input = input("Is the show on a weekend? (yes/no): ").strip().lower()

    is_weekend = weekend_input == "yes"

    discount = 0
    if is_member and age >= 21:
        discount = 3
        print('User qualifies for membership discount')
    else:
        print('User does not qualify for membership discount')
    print('Discount:', discount)

    extra_charges = 0
    if is_weekend or show_time == 'Evening':
        extra_charges = 2
        print('Extra charges will be applied')
    else:
        print('No extra charges will be applied')
    print('Extra charges:', extra_charges)

    if age >= 18:
        print('Ticket booking condition satisfied')
        ticket_count += 1
        service_charges = 0
        if seat_type == 'Premium':
            service_charges = 5
        elif seat_type == 'Gold':
            service_charges = 3
        else:
            service_charges = 1
        total_price = base_price + extra_charges + service_charges
        final_price = total_price - discount

        total_revenue += final_price

        print("\n------ TICKET SUMMARY ------")
        print("Base Price:", base_price)
        print("Extra Charges:", extra_charges)
        print("Service Charges:", service_charges)
        print("Discount:", discount)
        print("----------------------------")
        print("Final Price:", final_price)

    else:
        print('Ticket booking failed due to restrictions')

print("\n========== BOOKING SUMMARY ==========")
print("Total tickets requested:", number_of_tickets)
print("Successfully booked:", ticket_count)
print("Booking failed:", number_of_tickets - ticket_count)  
print("Total revenue: ₹", total_revenue)
