import math
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "error can not divide by 0"
    return a/b
def modulus(a,b):
    if b==0:
        return "error can not divide by 0"
    return a%b
def power(a,b):
    return a**b
def root(a):
    if a<b:
        return "error"
    return math.sqrt(a)
def percentage(a,b):
    return (a/100)*b
def number(message):
    while True:
        try:
            return float(input(message))
        except rongValue:
            print("rong input please enter a number")
def main_menu():
    while True:
        print("standard mode ")
        print("1. addition")
        print("2. subtSubtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. Square Root")
        print("8. Percentage")
        print("9. Back to Main Menu")
        choice = input("enter your choice ")
        if choice =="1":
            a= number('enter first number:')
            b= number("enter second number : ")
            print("Result:", add(a, b))
        elif choice=="2":
            a= number('enter first number:')
            b= number("enter second number : ")
            print("Result:", subtract(a, b))
        elif choice=="3":
            a= number('enter first number:')
            b= number("enter second number : ")
            print("Result:", multiply(a, b))
        elif choice=="4":
            a= number('enter first number:')
            b= number("enter second number : ")
            print("Result:", divide(a, b))
        elif choice=="5":
             a= number('enter first number:')
             b= number("enter second number : ")
             print("Result:", modulus(a, b))
        elif choice=="6":
            a= number('enter first number:')
            b= number("enter second number : ")
            print("Result:", power(a, b))
        elif choice=="7":
            a = number("Enter number: ")
            print("Result:", root(a))
        elif choice=="8":
            a = number("Enter percentage: ")
            b = number("Enter number: ")
            print("Result:", percentage(a, b))
        elif choice=="9":
            break
        else:
            print("rong choice. Please try again.")
            












    