import math


x = input("What is the first number? ")

y = input("What is the second number? ")

op = input("What is the format for these numbers such as +, /, -, *:  ")




if op == "+":
    result = int(x) + int(y)
    print("Here is you answer: ")
    print(result)

elif op == "-":
    result = int(x) - int(y) 
    print("Here is you answer: ")
    print(result)
elif op == "/":
    result = int(x) / int(y)
    print("Here is you answer: ")
    print(result)
elif op == "*":
    result = int(x) * int(y)
    print("Here is you answer: ")
    print(result)

else:
    print("You chose the wrong format")


