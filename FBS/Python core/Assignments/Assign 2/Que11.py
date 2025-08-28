# Accept amount from user
amount = int(input("Enter the amount: "))

# Available denominations (common Indian notes)
notes = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]

total_notes = 0
print("Notes needed:")

for note in notes:
    if amount >= note:
        count = amount // note   # how many notes of this type
        amount = amount % note   # remaining amount
        total_notes += count
        print(note, "x", count)

print("Minimum number of notes required:", total_notes)
