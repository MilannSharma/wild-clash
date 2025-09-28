import random

n = random.randrange(1,100)
a = -1
guesses = 0 
while (a!=n):
    a = int(input("Enter a guess number : "))
    if a>n:
        print("Lower number plse")
        guesses +=1
    
    elif (a<n):
        print("higher number plse")
        guesses +=1


print(f"you have gussed the number {n} correcly in {guesses} guesses ")
    
