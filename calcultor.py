def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "error: division by zero"
    else:
        return a/b
def calculate():
        print("====== simple calculator ======")
        a=float(input("enter your first number:"))
        b=float(input("enter your second number:"))
        operation=input("enter the operation:")
        if operation== "+" :
            print("Addition:",add(a,b))
        elif operation=="-":
            print("Subtraction:",subtract(a,b))
        elif operation=="*":
            print("Multiplication: ",multiply(a,b))
        elif operation=="/":
            print("Division:",divide(a,b))
        else:
            print("invalid operation")
calculate()
while True:
    choice = input("do you want to calculate again? (yes/no): ")
    if choice.lower()=="yes":
        calculate()
    elif choice.lower()=="no":
        print("End Calculation")
        break
    else:
        print("please enter yes or no:")
        






          

