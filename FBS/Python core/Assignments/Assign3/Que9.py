# Input marks for 5 subjects
marks = []
for i in range(1, 6):
    m = float(input(f"Enter marks of subject {i}: "))
    marks.append(m)

# Calculate total and percentage
total = sum(marks)
percentage = total / 5

print("Total Marks =", total)
print("Percentage =", percentage, "%")

# Determine grade
if percentage >= 75:
    print("Grade: Distinction")
elif percentage >= 60:
    print("Grade: First Class")
elif percentage >= 50:
    print("Grade: Second Class")
elif percentage >= 35:
    print("Grade: Pass Class")
else:
    print("Grade: Fail")
