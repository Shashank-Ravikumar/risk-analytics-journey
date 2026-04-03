print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >120:
    print("you may ride")
    age= int(input("whats your age?"))
    if age<12:
        bill = 0
        print("no ride")
    elif age<18:
        bill = 5
        print("5$")
    elif age>=45 and age<=55:
        bill=0
        print("your ride is free")
    else:
        bill=7
        print("bill is 7$")

    photo= input("do you want a photo?").lower()
    if photo =="yes":
        bill +=3
else:
    print("grow up")
print(f"your bill is {bill}")