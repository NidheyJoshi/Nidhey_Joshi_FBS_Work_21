# Input time in hours, minutes, and seconds

hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

# Convert everything into total seconds
total_seconds = (hours * 3600) + (minutes * 60) + seconds

print("Total seconds:", total_seconds)
