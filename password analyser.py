import string
import random

password = input("Enter your password: ")

score = 0

# Check password length
if len(password) >= 8:
    score += 1

# Check uppercase letter
if any(ch.isupper() for ch in password):
    score += 1

# Check lowercase letter
if any(ch.islower() for ch in password):
    score += 1

# Check digit
if any(ch.isdigit() for ch in password):
    score += 1

# Check special character
if any(ch in string.punctuation for ch in password):
    score += 1

# Display password strength
print("\nPassword Strength:")

if score <= 2:
    print("Weak Password")
elif score <= 4:
    print("Medium Password")
else:
    print("Strong Password")

# Suggest a stronger password
if score < 5:
    print("\nSuggestion: Use at least 8 characters.")
    print("Include uppercase, lowercase, numbers and symbols.")

    characters = string.ascii_letters + string.digits + string.punctuation
    new_password = ''.join(random.choice(characters) for i in range(12))

    print("Suggested Strong Password:", new_password)
else:
    print("Your password is strong!")