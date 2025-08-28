# Input gender and age
gender = input("Enter gender (male/female): ")
age = int(input("Enter age: "))

# Check eligibility
if gender == "male" and age >= 21:
    print("Person is eligible to marry ✅")
elif gender == "female" and age >= 18:
    print("Person is eligible to marry ✅")
else:
    print("Person is NOT eligible to marry ❌")
