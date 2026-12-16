import re
pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[$#@]).{8,12}$"
for _ in range(3):
    password = input()
    print("Valid" if re.match(pattern, password) else "Invalid")