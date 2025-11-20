#Simple Calculator 

import  math 

first_number = int(input("Enter the first number : "))
second_number = int(input("Enter the second number : "))
operator = input("Enter the operation you want to do (+, -, *, /) : ")

if operator == "+" :
    result = first_number + second_number
    print(f"The Addition of first_number and second_number is {result}")
elif operator == "-":
    result = first_number - second_number
    print(f"The Substraction of first_number and second_number is {result}")
elif operator == "*" :
    result = first_number * second_number
    print(f"The Multiplication of first_number and second_number is {result}")
elif operator == "/":
    if second_number == 0:
        print("Zero tends to infinity please choose another number")
    else:
        result = first_number / second_number
        print(f"The Division of first_number and second_number is {result}")
else :
    print('Operator is invalid ')