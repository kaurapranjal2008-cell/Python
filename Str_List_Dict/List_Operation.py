N = int(input("Enter number of subjects : "))
List = []
i=0
j=0
print("Enter marks : ")

while(i<N):
    a = float(input())
    List.append(a)
    i+=1

sum=0
while(j<len(List)):
    sum+=List[j]
    j+=1
print("Sum is : ",sum)
print("Average is : ",sum/N)
max = List[0]
k=1
while(k<len(List)):
    if(List[k]>max):
        max=List[k]
    k+=1

print("Max element : ",max)

min = List[0]
m=1
while(m<len(List)):
    if(List[m]<min):
        min=List[m]
    m+=1
print("Min element : ",min)