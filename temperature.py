def celsius_to_fahrenheit(celsius): # the def is a function, in this instance it converts celsius to fahrenheit
    return celsius * 9/5 + 32 


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5

try:
    temperature = float(input("Enter the temperature value : "))

    input_unit = input("Enter the input unit (C/F) : ")
    if not (input_unit == "C" or input_unit == "F"): # the if not is a shortcut for if input_unit != "C" and input_unit != "F"
        raise ValueError("Invalid Input Unit. Enter C or F") # Besides ValueError, you can also raise IndexError, KeyError, TypeError)
    output_unit = input("Enter the output unit (C/F) : ") 
    if not (output_unit == "C" or output_unit == "F"):
        raise ValueError("Invalid Input Unit. Enter C or F")
    
    # Perform temperature conversion

    ending = ""
    converted_temperature = 0

    if input_unit == 'C' and output_unit == "F":
        converted_temperature = celsius_to_fahrenheit(temperature)
    elif input_unit == "F" and output_unit == "C":
        converted_temperature = fahrenheit_to_celsius(temperature)
    elif input_unit == output_unit:
        converted_temperature = temperature
        ending = ", duh"
    else: 
        raise ValueError("Invalid Input/Output Unit")

    print(f"{temperature}{input_unit} is {converted_temperature}{output_unit}{ending}")

except ValueError as e:
    print("[An error occured] ", e) 


