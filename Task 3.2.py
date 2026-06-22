#word scramble
words = ['python','javascript', 'java','automation' ,'pytest' , 'guvi', 'selenium']
import random

choose = random.choice(words)
print(choose)

#string manipulation
scramble = list(choose)
print(scramble)

random.shuffle(scramble)

print(scramble)
together = ''.join(scramble)
print(together)

attempt = 0
#Loop
while attempt < 3:
    guess = (input("enter your unscramble word:"))
#condition
    if guess !=choose:
        attempt += 1
        print("you have guessed incorrectly, out of 3 attempt you used " +str(attempt))
        continue
    if guess == choose:
        print("Awesome, you guessed correctly")
        break



































































