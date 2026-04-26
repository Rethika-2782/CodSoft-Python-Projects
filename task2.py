print("Simple calculator")
while True:
    print("\nNew calculator")
    a=float(input("Enter the first number:"))
    b=float(input("Enter the second number:"))
    print("\nChoose operation")
    print(" + Addition")
    print(" - Subtraction")
    print(" * Multiplication")
    print(" / division")
    print(" q Quit")
    choice = input("Enter choice: ")
    if choice == '+':
        print(f"Result:{a}+{b}={a+b}")
    elif choice =='-':
        print(f"Result:{a}-{b}={a-b}")
    elif choice =='*':
        print(f"Result:{a}*{b}={a*b}")
    elif choice =='/':
        if b!=0:
            print(f"Result:{a}/{b}={a/b}")
        else:
            print("Error:Does not defined")
    elif choice == 'q':
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
