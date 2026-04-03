import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

images=[rock, paper, scissors]
to= int(input("choose"))
print(images[to])
game= random.randint(0,2)
print(images[game])
if to==game:
    print("draw")
elif to==0 and game==1:
    print("lose")
elif to==1 and game==2:
    print("lose")
elif to==2 and game ==0:
    print("lose")
else:
    print("win")