# Task 2: Using the Math Module for Calculations

import math

def calculate_math_functions():
    """
    Asks the user for a number and calculates its square root, natural logarithm,
    and sine using the math module.
    Displays the calculated results.
    """
    try:
        num_input = float(input("Enter a number: "))

        # Calculate square root
        sqrt_result = math.sqrt(num_input)
        print(f"Square root: {sqrt_result}")

        # Calculate natural logarithm (log base e)
        # Check for positive number as log is not defined for non-positive numbers
        if num_input > 0:
            log_result = math.log(num_input)
            print(f"Logarithm: {log_result}")
        else:
            print("Logarithm: Undefined for non-positive numbers.")

        # Calculate sine (in radians)
        sine_result = math.sin(num_input)
        print(f"Sine: {sine_result}")

    except ValueError:
        print("Invalid input. Please enter a valid number.")

# Call the function to execute Task 2
calculate_math_functions()