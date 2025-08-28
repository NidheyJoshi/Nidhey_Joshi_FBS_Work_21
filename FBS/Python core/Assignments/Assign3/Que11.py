# Input per person ticket price
ticket_price = float(input("Enter ticket price per person: "))

total_amount = 0

# Accept age of 5 people
for i in range(1, 6):
    age = int(input(f"Enter age of person {i}: "))
    
    if age < 12:
        fare = ticket_price * 0.70   # 30% discount
    elif age > 59:
        fare = ticket_price * 0.50   # 50% discount
    else:
        fare = ticket_price          # full ticket
    
    print(f"Person {i} (Age {age}) ticket cost: {fare}")
    total_amount += fare

print("\nTotal ticket amount for 5 people:", total_amount)
