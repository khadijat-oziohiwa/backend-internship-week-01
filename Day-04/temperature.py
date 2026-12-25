#Function to convert Celsius to Fahrenheit

def celsius_to_fahrenheit(C):
    return C * 9/5 + 32

temp = float(input("Enter a temperature in Celsius: "))
result = celsius_to_fahrenheit(temp)
print(f"Your temperature in Fahrenheit: {result} F")
