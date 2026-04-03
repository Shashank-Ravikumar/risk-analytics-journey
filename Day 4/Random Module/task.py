import random

print(random.randint(1,10))

random_numer= random.random()*1000
print(random_numer)

random_float= random.uniform(1,10)*10
print(random_float)



heads=1
tails=2
value= (random.randint(heads,tails))
if value==1:
    print("heads")
else:
    print("tails")
