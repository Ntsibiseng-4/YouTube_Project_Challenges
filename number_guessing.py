import random

randomNumber = random.randint(1, 100)

''' Another way to have the please enter a valid number line printed
try:
  guess = int(input('Guess the number between 1 and 100))
  HAVE THE REST OF THE CODW BLOCK BELOW HERE!
except ValueError:
  print(Please enter a valide number)
'''

while True:  #For repetation
    guess = input("Guess the number between 1 and 100: ")
    
    if guess.isdigit():   #Converting string to a number
        guess = int(guess)
        if guess > randomNumber:
          print("Too high!")
        elif guess < randomNumber:
          print("Too low!")
        else:
          print("Congratulations! You guess the number.")
          break
    else:
        print("Please enter a valid number")