"""
This program creates a custom username and password.
It uses your name and birthday to make a creative and secure combination.
"""

print("This program creates a custom username and password.")
print("It uses your name and birthday to generate secure login info.")
print()

# variables created in the global namespace
symbols = ["!", "@", "#", "$", "%"]
user_info = []

def validate_month(birthday_str):
    try:
        month = int(birthday_str[:2]) # variable created in the function namespace
        if month < 1 or month > 12:
            return "Warning: The month in your birthday may not be valid."
        else:
            return ""
    except:
        return "Could not read the month correctly."

def generate_username(first, last, bday):
    username_result = first[0].lower() + last[:3].lower() + bday[:2]
    return username_result

def create_password(first, last, bday):
    symbol = symbols[2]
    password_result = bday[3:] + symbol + first[-2:] + last[:2].upper()
    return password_result

# asking the user for their info and storing it in the list
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
birthday = input("Enter your birthday (MM/DD): ")

user_info.append(first_name)
user_info.append(last_name)
user_info.append(birthday)

# generating a username using function with return value
username = generate_username(first_name, last_name, birthday)

# generating a password using function with return value
password = create_password(first_name, last_name, birthday)

# printing the new username and password
print()
print("Your new username is: " + username)
print("Your new password is: " + password)

# try/except using function with parameter and return value
validation_message = validate_month(birthday)
if validation_message:
    print(validation_message)

# iterating through name
print()
print("Each letter in your first name: ")
for letter in first_name:
    print("Letter:" + letter)
print("Total letters in your first name: " + str(len(first_name)))

print()
if "@" in password or "#" in password:
    print("Your password contains a special character.")
else:
    print("Your password does not contain @ or #.")

# "saving" passwords in a list
saved_passwords = []
saved_passwords.append(password)
saved_passwords.append("backup_password")
saved_passwords.sort()

print()
print("Saved passwords list (sorted):")
print(saved_passwords)

print()
print("First 4 characters of each password: ")
for pw in saved_passwords:
    print("-" + pw[:4])
