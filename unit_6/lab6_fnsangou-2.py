print("Welcome to Guess My Number!")

import random
play_again="y"
while play_again.lower() =="y":
   computer_number = random.randint(1,100)
   number_of_guesses = 0
   user_guess = " "
   while user_guess != computer_number:
        user_guess = int(input("Guess a number between 1 and 100: "))
        number_of_guesses = +1
        if user_guess < computer_number:
            print("Too low! Try again ")
        elif user_guess < computer_number:
            print("Too high! Try angain")
        else:
            print(f"Congratulations! You tried {number_of_guesses} times!") 
print("Thank you for playing")

