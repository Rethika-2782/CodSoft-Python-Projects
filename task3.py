import random
#ask for the password length
length=int(input("Enter the password length:"))
#ask for complexity
print("choose password complexity:")
print("1 - Easy( only letters)")
print("2 - Medium( letters + Numbers)")
print("3 - Strong(letters + Numbers + Symbols)")
choice = int(input("Enter your choice (1/2/3): "))
#defining the characters
letters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers="0123456789"
symbols="!@#$%^&*()?"
#select characters based on choice
if choice == 1:
    chars=letters
elif choice == 2:
    chars=letters+numbers
elif choice == 3:
    chars=letters+numbers+symbols
else:
    print("invalid choice,using Strong by default")
    chars=letters+numbers+symbols
#generate password
password=""
for i in range(length):
    password=password+random.choice(chars)
#show password
print("Generated Password:",password)
