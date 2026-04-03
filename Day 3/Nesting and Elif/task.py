print("welcome to the rollercoaster")
height= int(input("what's your height in centimeters?: "))

if height >=120:
    print("you can ride that thing boi")
    age= int(input("how old are you?"))
    if age>=18:
        print("pay up 12$, big dawg")
    elif age<=12:
        print("pay 5$, little boi")
    else:
        print("pay 7$, middle boi")

else:
    print("grow taller, little boy")