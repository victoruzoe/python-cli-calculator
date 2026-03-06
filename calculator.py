"""

Gomycode Checkpoint Objective
- Create a calculator program that allows the user to perform mathematical operations on two numbers using basic
functions and a dictionary to store the operations. The program should also have the ability to continue calculations
with the result of previous calculations.

"""

# Create four basic mathematical functions: 'add', 'subtract', 'multiply', and 'divide'
# Each function takes two numbers and returns the result of the operation.

def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    # Handle division by zero to prevent program crash
    if y == 0:
        return "Error: Division by zero is not allowed"
    return x / y


# Create a dictionary 'operations' that assigns the functions to their corresponding operation symbols.
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


# Create a function 'calculator' that performs the calculation process
def calculator():

    # Prompt the user to input the first number
    first_number = float(input("Input the first number: "))

    # Use a for loop to print the available operation symbols
    print("Available operations:")
    for symbol in operations.keys():
        print(symbol)

    # Create a while loop that will continue to run until the user chooses to end the current calculation
    process = True

    while process:

        # Prompt the user to select an operation symbol
        user_input = input("Select '+', '-', '*', '/', or type 'quit' to exit: ")

        # Allow the user to exit the calculator
        if user_input == "quit":
            print("Calculator closed.")
            break

        # Check if the selected operation is valid
        if user_input in operations:

            # Prompt the user to input the second number
            second_number = float(input("Input the second number: "))

            # Use the dictionary to retrieve the function corresponding to the selected operation symbol
            calculation_function = operations[user_input]

            # Perform the calculation and store the result in 'answer'
            answer = calculation_function(first_number, second_number)

            # Print the equation and the result of the calculation
            print(f"{first_number} {user_input} {second_number} = {answer}")

            # Ask the user if they would like to continue using the result as the first number
            should_continue = input(
                "Continue using the result as the first number for further calculations? (YES/NO/QUIT): "
            ).upper()

            # If the user chooses to continue, update 'first_number' to the value of 'answer'
            if should_continue == "YES":
                first_number = answer
                print(f"New starting number: {first_number}")

            # If the user chooses to start a new calculation, request a new first number
            elif should_continue == "NO":
                first_number = float(input("Enter a new first number: "))

            # If the user chooses to quit, end the loop
            else:
                print("Ending calculator session.")
                process = False

        # Handle invalid operation inputs
        else:
            print(f"'{user_input}' is not a valid operation.")


# Run the calculator program
calculator()