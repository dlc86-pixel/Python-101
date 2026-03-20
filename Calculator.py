def calculator():
    print("Simple Calculator")
    print("Operations: +  -  *  /")

    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            operator = input("Enter operation (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Cannot divide by zero")
                    continue
                result = num1 / num2
            else:
                print("Unable to perform operation")
                continue

            print("Result:", result)

        except:
            print("Invalid input. Please enter numbers only.")
            continue

        again = input("Do you want to perform another operation? (yes/no): ").lower()
        if again != "yes":
            print("Goodbye!")
            break

calculator()