class Animal:
    def __init__(self, name, animal):
        self.name = name
        self.animal = animal

my_dictionary = { 
    "Puppy": Animal("Puppy", "Dog"), # Puppy is the key, and Animal("Pup", "Dog") is the value
    "Lamb": Animal("Lamb", "Sheep"),
    "Duckling": Animal("Duckling", "Duck")
}
my_dictionary["Puppy"].animal = "Bark" # Changes the value of Puppy 
pup = my_dictionary["Puppy"] 
print(pup.animal)

my_dictionary["Lioness"] = Animal("Lioness", "Lion") # Adds new element by assigning value to new key
li = my_dictionary["Lioness"]
print(li.animal)


