# Working with Functions in Python
password = input("Enter a password: ")
def check_password_strength(password):
    if len(password) >= 10:
        print("Password is strong.")
    elif len(password) >= 6:
        print("Password is medium.")
    else:
        print("Password is weak.")

check_password_strength(password)

'''
Exercise: Write a function that takes two parameters: price and discount. The function should validate the inputs,
calculate the discounted price, and return the result. If the inputs are invalid, it should return appropriate error messages.

What the Function Does
Validates Inputs: Checks if both price and discount are valid numbers (integers or floats). 
If not, it returns specific error messages like "The price should be a number".
Validates Ranges: Ensures the price is greater than 0 and the discount falls between 0 and 100 (inclusive). 
If out of range, it returns descriptive error strings.
Calculates the Discount: Converts the discount percentage to a value and subtracts it from the original price 
(price - (price * discount / 100)).
Returns the Result: Outputs the final discounted price as a number.

'''
# Solution: Apply Discount Function
price = int(input("Enter the price: "))
discount = int(input("Enter the discount percentage: "))

def apply_discount(price, discount):
    # 1. Check if price is a valid number (int or float) and exclude booleans
    if type(price) not in (int, float):
        return "The price should be a number."
        
    # 2. Check if discount is a valid number (int or float) and exclude booleans
    if type(discount) not in (int, float):
        return "The discount should be a number."
        
    # 3. Check if price is greater than 0
    if price <= 0:
        return "The price should be greater than 0."
        
    # 4. Check if discount is within the valid range [0, 100]
    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100."
        
    # 5. Calculate and return the final discounted price
    return price * (1 - discount / 100)
discounted_price = apply_discount(price, discount)
print("Discounted Price:", discounted_price)