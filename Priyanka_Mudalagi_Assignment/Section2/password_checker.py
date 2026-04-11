# Password Strength Checker

password = input("Enter your password: ")

score = 0

# Check length
if len(password) >= 8:
    score += 1
else:
    print("Password should be at least 8 characters long")

# Check uppercase
if any(char.isupper() for char in password):
    score += 1
else:
    print("Add at least one uppercase letter")

# Check lowercase
if any(char.islower() for char in password):
    score += 1
else:
    print("Add at least one lowercase letter")

# Check numbers
if any(char.isdigit() for char in password):
    score += 1
else:
    print("Add at least one number")

# Check special characters
special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?/"

if any(char in special_chars for char in password):
    score += 1
else:
    print("Add at least one special character")

# Final result
print("\nPassword Score:", score)

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")
