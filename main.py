try:
    a = int(input("Enter the first number"))
    b = int(input("Enter the second number"))
    print("what kind of operation do you want to perform . \n Press + for addition \n Press - for Subtraction \n Press / for division \n Press* for multiplication" )

    o = input("Enter the operation")

    match o:
        case "+":
            print(f"The Result is {a+b}")
        case "-":
            print(f"The Result is {a - b}")
        case "*":
            print(f"The Result is {a * b}")
        case "/":
            print(f"The Result is {a / b}")
        case default:
            print("There was a Error")

except Exception as e:
    print("Enter a  valid value of a and b")