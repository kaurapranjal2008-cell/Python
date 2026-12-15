#Calculator
print("Menu-Driven Calculator")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.Exit")
print("\n")
a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
choice = int(input("Enter choice : "))

def Addition(a,b):
    sum = a+b
    return sum

def Subtraction(a,b):
    diff = a-b
    return diff

def Product(a,b):
    Prod = a*b
    return Prod

def Division(a,b):
    Div = a/b
    return Div

if(choice==1):
    print("Sum : ",Addition(a,b))
elif(choice==2):
    print("Difference : ",Subtraction(a,b))
elif(choice==3):
    print("Product : ",Product(a,b))
elif(choice==4):
    print("Division : ",Division(a,b))
elif(choice==5):
    print("Thank You for using Calculator")
