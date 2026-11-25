#Program to count number of vowels
word = str(input("Enter word : "))
i=0
count=0

while(i<len(word)):
    if(word[i]=='a' or word[i]=='e' or word[i]=='i' or word[i]=='o' or word[i]=='u'):
        count+=1
    elif(word[i]=='A' or word[i]=='E' or word[i]=='I' or word[i]=='O' or word[i]=='U'):
        count+=1
    i+=1

print("Number of vowels : ",count)
