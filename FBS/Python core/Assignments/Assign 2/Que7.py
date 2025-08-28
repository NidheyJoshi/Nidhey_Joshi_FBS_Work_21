# Input a three-digit number
num = int(input("Enter a three-digit number: "))

# Extract digits
digit1 = num // 100        # hundreds place
digit2 = (num // 10) % 10  # tens place
digit3 = num % 10          # ones place

# Sum of digits
total = digit1 + digit2 + digit3

print("Sum of digits:", total)
