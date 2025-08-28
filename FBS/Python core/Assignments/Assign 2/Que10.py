# Input a three-digit number
num = int(input("Enter a three-digit number: "))

# Extract digits
digit1 = num // 100        # hundreds place
digit2 = (num // 10) % 10  # tens place
digit3 = num % 10          # ones place

# Reverse the number
reverse_num = (digit3 * 100) + (digit2 * 10) + digit1

print("Reversed number:", reverse_num)
