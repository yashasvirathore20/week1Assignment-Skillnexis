def temp_conversion(cel):
    fahren = cel * 9/5 + 32
    return fahren

cel = float(input("Enter temperature in Celsius: "))
print("Temperature in Fahrenheit: ",temp_conversion(cel))