print("welcome to the rollercoaster")
height= int(input("what's your height in centimeters?: "))
bill=0
if height >=120:
    print("you can ride that thing boi")
    age= int(input("how old are you?"))
    if age>=18:
        bill= 12
        print("that's gonna be 12$, big dawg")
    elif age<=12:
        bill= 5
        print(" you'll have to pay 5$, little boi")
    else:
        print("that'll be 7$, middle boi")
        bill=7
    photo= input("want your face snapped? yes or no?")
    if photo=="yes":
        bill+=3
    print(f"your total is {bill}")

else:
    print("grow taller, little boy")