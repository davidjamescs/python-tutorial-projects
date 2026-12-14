# Errors and Exceptions in Python
try:
    number = int(input("Enter a number: "))
    print(number)
except ValueError:
    print("Invalid input! Please enter a valid number.")
'''
Exercise: Write a program that prompts the user for the number of failed login attempts but doesn't crash 
if the user enters text instead of a number. Instead, it should display an error message and ask the user to enter a valid number.
'''
try:
    attempts = int(input("Enter the number of failed login attempts: "))
    print("Number of failed login attempts:", attempts)
except ValueError:
    print("Invalid input! Please enter a valid number.")