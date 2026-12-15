N = int(input("Enter number : "))
i=2
flag=True

def Prime(n):
    while(i*i<=N):
        if(N%i==0):
            flag=False
            break
    if(flag):
        print("Number is prime")
    else:
        print("Number is not prime")

Prime(N)