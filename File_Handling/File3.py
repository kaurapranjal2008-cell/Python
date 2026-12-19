#program to handle a missing or empty data file
try:
    file = open("demo1.txt","r")
    data = file.read()

    if(data==""):
        print("File is empty")
    else:
        print(data)
    file.close()
except FileNotFoundError:
    print("File is empty or missing")
