# Input cost price and discount percentage
cost_price = float(input("Enter cost price of book: "))
discount_percent = float(input("Enter discount percentage: "))

# Calculate discount
discount = (cost_price * discount_percent) / 100

# Calculate selling price
selling_price = cost_price - discount

print("Selling Price of the book:", selling_price)
