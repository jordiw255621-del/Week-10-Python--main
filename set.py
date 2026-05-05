# A set is a collection that has no duplicates (Only unique values)
# Each item only appears ONCE
# Can check quickly "Is 5 in this set"

my_set = [1, 2, 5, 9, 3, 3, 3, 59, 2] # No specific order needed
fruits = { "Mango", "Grape", "Orange", "Strawberry" }
#my_set.add(4 * 2) # .add to add to a set
#my_set.remove(59) # .remove to remove a value in a set

set(my_set) # Removes duplicates 
print(my_set)

fruits.add("Mandarin")
fruits.remove("Grape")
fruits.discard("Mandarin") # Can use both .remove and .discard to remove value in a set
print(fruits)

# Can use Set to quickly check if an element belongs in a set
if "Mango" in fruits:
    print("List Contains Mango") 


# Intersection (AND Operation)
car_brands = { "BMW", "Toyota", "Mercedes", "Mazda" }
expensive_brands = { "BMW", "Mercedes" }

print(car_brands & expensive_brands) # Prints anything thats in both car_brands AND expensive_brands

# Union (Combine everything from both sets, without duplicate)
a = {1, 2, 3}
b = {1, 2, 3, 4, 5, 6}
print(a | b) # This will print everything in a and b
print(b - a) # This will print everything in 'b' that is not in 'a'

a = {1, 2}
b = {2, 3}

result = a.union(b) # Creates a new set 
print(a.union(b)) # New set is combined a & b = {1, 2, 3}

j = {1, 2}
j |= {2, 3}
print(j)
