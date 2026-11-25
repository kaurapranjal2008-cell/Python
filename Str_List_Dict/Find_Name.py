List = ["Pranjal","Ayush","Shreyash","Siddharth","Tanishq","Harsh","Aryan"]

name = str(input())

i=0
while(i<len(List)):
    if(List[i]==name):
        print("Found at index ",i)
        break
    i+=1
    if(i==len(List)):
        print("Not found")
