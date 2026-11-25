marks = int(input("Enter marks : "))

if(marks==100 or marks>=90):
    print("Grade : A")
elif(marks>=80 and marks<90):
    print("Grade : AB")
elif(marks>=70 and marks<80):
    print("Grade : B")
elif(marks>=60 and marks<70):
    print("Grade : BC")
elif(marks>=50 and marks<60):
    print("Grade : C")
else:
    print("Grade : F")
