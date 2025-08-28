# Input a three-digit number
num = int(input("Enter a three-digit number: "))

# Reverse the number
rev = (num % 10) * 100 + ((num // 10) % 10) * 10 + (num // 100)

# Check palindrome
if num == rev:
    print(num, "is a Palindrome number ✅")
else:
    print(num, "is NOT a Palindrome number ❌")
