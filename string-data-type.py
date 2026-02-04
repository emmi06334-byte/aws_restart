myString = "This is a string."
print(myString)

print(type(myString))
print(myString + " is of the data type " + str(type(myString)))

FirstString = "Water"
SecondString = "Fall"
ThirdString = FirstString + SecondString
print(ThirdString)


name = input("What is your name ?")
print(name)


color   = input("What is your favorite color ?")
animal = input("What is your favorite animal ?")
print("{}, you like a {} {}!" .format(name,color,animal))