class InvalidSpeedError(Exception):
    pass

try:
    speed = int(input("Enter vehicle speed: "))

    if speed < 0:
        raise InvalidSpeedError("Speed cannot be negative!")

    elif speed > 120:
        raise InvalidSpeedError("Speed exceeds the allowed limit!")

    else:
        print("Valid Speed:", speed)
        print("Speed is within the allowed limit.")

except ValueError:
    print("Error: Please enter a valid number!")

except InvalidSpeedError as e:
    print("Error:", e)

finally:
    print("Program execution completed.")