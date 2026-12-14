'''
What the program does: It asks the user for a password and checks:
1. The length of the password
2. If it contains uppercase letters
3. If it contains lowercase letters
4. If it contains numbers
5. If it contains special characters
It then gives a score and classification
'''
import string # Import is there to allow us the string module/library
password = input("Enter your password: ") # The variable password is there to store the the user's password.
score = 0 # The variable score is there to keep a record of the password score. It starts at 0 and will be incremenented by 1.

# Check the length of the password
if len(password) >= 8: # If the length of the password is greater than or equal to 8, then the score will be incremented by 1.
    score += 1

# Check for uppercase letters
if any(char.isupper() for char in password):
    score += 1

if any(char.islower() for char in password): # Check for lowercase letters
    score += 1

# Check for numbers
if any(char.isdigit() for char in password):
    score += 1

# Check for special characters
if any(char in string.punctuation for char in password):
    score += 1

#Classify the password strength based on the store into "Weak", "Moderate", or "Strong"
if score <= 2:
    print("Your password is Weak." )
elif score == 3:
    print("Your password is Moderate.")
else:
    print("Your password is Strong.")