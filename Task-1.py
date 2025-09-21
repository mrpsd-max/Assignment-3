# Task 1: Calculate Factorial Using a Function

def factorial(number):
    """
    Calculates the factorial of a given number using a loop.

    Args:
        number: An integer for which to calculate the factorial.

    Returns:
        The factorial of the number.
    """
    if not isinstance(number, int) or number < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    if number == 0:
        return 1
    else:
        result = 1
        for i in range(1, number + 1):
            result *= i
        return result

# Call the function with a sample number and print the output.
sample_number_task1 = 5
print(f"The factorial of {sample_number_task1} is: {factorial(sample_number_task1)}")