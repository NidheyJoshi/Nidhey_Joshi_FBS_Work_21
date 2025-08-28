# Predefined user ID and password
userid = "nidhey"
password = "12345"

# Take input from user
u = input("Enter User ID: ")
p = input("Enter Password: ")

# Check validity
if u == userid and p == password:
    print("Login Successful ✅")
else:
    print("Invalid User ID or Password ❌")
