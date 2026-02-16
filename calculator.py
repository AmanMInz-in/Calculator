while True:
    print("Press 1 For addition: ")
    print("press 2 for subtraction")
    print("press 3 for multiplication")
    print("press 4 for division")
    print("press 5 to exit")
    try:
        i = int(input("enter your number: "))
        if i==1:
            num1=int(input("enter your first number "))
            num2=int(input("enter your second number "))
            addition=num1+num2
            print("Sum of given two number is :",addition)
        elif i==2:
            num1=int(input("enter your first number "))
            num2=int(input("enter your second number "))
            subtract=num1-num2
            print("The Subtraction Of Given Two Number Is :",subtract)
        elif i==3:
            num1=int(input("enter your first number"))
            num2=int(input("enter your second number"))
            mul=num1*num2
            print("The Multiplication OF Given Two Number Is :",mul)
        elif i==4:
            num1=int(input("enter your first number"))
            num2=int(input("enter your second number"))
            if num2 == 0:
                print("Error: Cannot divide by zero!")
            else:
                div=num1/num2
                print("The Division Of Given Two Number Is :",div)
        elif i==5:
            print("Thank you for using Calculator!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")
    except ValueError:
        print("Error: Please enter a valid integer!")



    