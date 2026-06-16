import string

print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter your password: ")

strength = 0

# Length Check
if len(password) >= 8:
    strength += 1

# Uppercase Check
if any(char.isupper() for char in password):
    strength += 1

# Lowercase Check
if any(char.islower() for char in password):
    strength += 1

# Number Check
if any(char.isdigit() for char in password):
    strength += 1

# Special Character Check
if any(char in string.punctuation for char in password):
    strength += 1


# Result
if strength <= 2:
    print("Weak Password")

elif strength == 3 or strength == 4:
    print("Medium Password")
else:
    print("Strong Password")