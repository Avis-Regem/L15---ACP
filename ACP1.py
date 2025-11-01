import math

def calculate_circumference(radius):
    """Calculate the circumference of a circle given its radius."""
    return 2 * math.pi * radius

# Get user input
try:
    user_input = float(input("Enter the radius of the circle: "))
    if user_input < 0:
        print("Radius cannot be negative.")
    else:
        circumference = calculate_circumference(user_input)
        print(f"The circumference of the circle is: {circumference:.2f}")
except ValueError:
    print("Please enter a valid number for the radius.")