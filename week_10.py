grocery_list = { "Banana", "Apple", "Orange", "Mandarin" } # Creates a set with fruits
print(len(grocery_list)) # prints the length of set
purchased = set() # Empty set 
purchased.add("Apple") 
purchased.add("Mandarin")
print(grocery_list | purchased) # Prints both grocery_list and purchased list
print(grocery_list - purchased) # Prints grocery_list MINUS purchased list

fruits = {'apple': 5, 'banana': 3, 'orange': 2} 
fruits["mandarine"] = 7 # Add a pair with a key called "mandarine" with a value of 7
print(fruits["banana"]) #print key of banana
fruits["orange"] = 5 # changes value of orange to 5
print(fruits) # prints dictionary "fruits"

for key in fruits: # iterates through the keys in the dictionary
    print(key) 
for value in fruits.values(): # iterates through the values in the dictionary
    print(value)  
