List = [34,45,67,78,89,90]

def Average(List):
    i=0
    sum=0
    while(i<len(List)):
        sum += List[i]
        i += 1

    return sum

total = Average(List)

print("Average of marks : ",total/len(List))