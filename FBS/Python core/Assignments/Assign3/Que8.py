import random

# Predefined user ID and password
userid = "nidhey"
password = "12345"

# Step 1: Take login input
u = input("Enter User ID: ")
p = input("Enter Password: ")

# Step 2: Verify credentials
if u == userid and p == password:
    # Generate 4-digit random captcha
    captcha = random.randint(1000, 9999)
    print("Captcha:", captcha)
    
    # Ask user to re-enter captcha
    entered = int(input("Enter the captcha number: "))
    
    # Step 3: Verify captcha
    if entered == captcha:
        print("Login Successful ✅")
    else:
        print("Captcha Mismatch ❌ Login Failed")
else:
    print("Invalid User ID or Password ❌")
