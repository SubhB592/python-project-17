
pwd = input("Enter password: ")

score = 0

if len(pwd) >= 8:
    score += 1

if any(c.isupper() for c in pwd):
    score += 1

if any(c.isdigit() for c in pwd):
    score += 1

if any(not c.isalnum() for c in pwd):
    score += 1

levels = ["Weak", "Weak", "Fair", "Good", "Strong"]

print("Strength:", levels[score])
