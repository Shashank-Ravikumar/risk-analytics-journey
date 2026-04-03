print("welcome to tip calculator")
bill= int(input("enter your bill: "))
tip= int(input("enter your tip percentage: "))
people=int(input("enter how many people were there?: "))
tbill= ((bill*(tip/100))+bill)/people
print(f"the amount to be paid by each person is {tbill}")