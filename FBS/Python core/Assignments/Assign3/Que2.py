# Input a single alphabet
ch = input("Enter an alphabet: ")

# Convert to lowercase for easy checking
ch = ch.lower()

# Check vowel or consonant
if ch in ['a', 'e', 'i', 'o', 'u']:
    print("It is a Vowel.")
else:
    print("It is a Consonant.")
