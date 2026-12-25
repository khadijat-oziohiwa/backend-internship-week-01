#Default parameter values
def my_function(name = "friend"):
    print("Hello", name)

my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")

name = input("Enter your name: ")
result = my_function(name)
print(result)


#Keyword Arguments

def myfunction(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)

myfunction(animal="dog", name = "Buddy")