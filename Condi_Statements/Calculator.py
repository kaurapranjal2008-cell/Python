print("**************Calculator**************")
print("1.Add")
print("2.Subtract")
print("3.Multiplication")
print("4.Division")
print("5.Exit")
op = int(input("Enter operator : "))
a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))

if(op==1):
    print("Sum is : ",a+b)
elif(op==2):
    print("Difference is : ",a-b)
elif(op==3):
    print("Product is : ",a*b)
elif(op==4):
    print("Division is : ",a/b)
elif(op==5):
    print("Calculator terminated")
    print("Thank You!")