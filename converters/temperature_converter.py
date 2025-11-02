

# Define a function to convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    # Formula: Fahrenheit = (Celsius * 9/5) + 32
    return (celsius * 9/5) + 32

# Ask the user to enter temperature in Celsius
c = float(input("Enter temperature in Celsius: "))

# Call the function with user's input and print the result
# :.2f formats the output to 2 decimal places
print(f"{c}°C = {celsius_to_fahrenheit(c):.2f}°F")