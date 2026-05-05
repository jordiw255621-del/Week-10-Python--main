# An exception is what happens when python hits an error that stops the program unless you handle it
# Things that cause exceptions: Dividing by zero, accessing a list index that doesn't exist, converting string to int
# Exceptions help catch errors to fix

while True:
    try:
        number = int(input('Enter an integer: '))
        break  # Exit the loop if the input is successfully converted to an integer
    except ValueError: # If the input is not a valid integer, catch the exception
        print("Invalid input. Please enter an integer!")

# Now you can proceed with the 'number' variable containing a valid integer.
print(f"You've entered {number}")

# If you try to index a Python list with an index that's not in range, an IndexError exception will be raised:
try:
    # Creating a list
    my_list = [10, 20, 30, 40, 50]
    
    # Trying to access an out-of-range index
    value = my_list[10]
except IndexError as e:
    # Handling the IndexError exception
    print(f"IndexError: {e}: The specified index is out of range.")

# Similarly, if you try to index a Python dictionary with a key that does not exist, a KeyError exception will be raised. Here's an example:
try:
    # Creating a dictionary
    my_dict = {'name': 'Alice', 'age': 25, 'city': 'Wonderland'}
    
    # Trying to access a non-existent key
    favorite_color = my_dict['favorite_color']
except KeyError as e:
    # Handling the KeyError exception
    print(f"KeyError: {e}: The specified key does not exist in the dictionary.")
