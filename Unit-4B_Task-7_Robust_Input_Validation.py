while True:
    try:
        age = int(input("Enter your age: "))

        if age < 0:
            print("Error: Age cannot be negative!")
        elif age > 120:
            print("Error: Please enter a valid age!")
        else:
            print("Valid age:", age)
            break

    except ValueError:
        print("Error: Please enter numbers only!")

print("Program execution completed.")