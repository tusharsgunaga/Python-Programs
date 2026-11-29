p = input("Enter Password: ")
upper = 0
lower = 0
digit = 0
special = 0

if len(p) >= 8:
    print("Password has enough characters")
else:
    print("The password must contain atleast 8 characters")

for i in p:
    if i.isupper():
        upper += 1
    if i.islower():
        lower += 1
    if i.isdigit():
        digit += 1
    else:
        special += 1
if len(p) >= 8 and upper > 0 and lower > 0 and digit > 0 and special > 0:
    print("Strong Password")
elif len(p) >= 8 and upper > 0 or lower > 0 or digit > 0 or special > 0:
    print("Medium Password")
else:
    print("Weak Password")