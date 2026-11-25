#Program to print prime numbers between 1 and 100
i=2 
while(i<=100):
    flag=False
    j=2
    while(j*j<=i):
        if(i%j==0):
            flag=True
            break
        j+=1
    if(flag==False):
        print(i)
    i+=1