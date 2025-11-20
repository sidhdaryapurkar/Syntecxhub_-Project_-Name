import random

def number_guessing_game():
    
    secret_number = random.randint(1, 10)
    max_guesses = 3
    guesses_taken = 0
    
    print(f"I'm thinking of a number between 1 and 10. You have {max_guesses} guesses.")
    
    
    while guesses_taken < max_guesses:
        print("*" * 10)  
        
        while True:
            guess_input = input("Take a guess enter a number in between 1 to 10 : ")
            try:
                guess = int(guess_input)

                break 
            except ValueError:                
                print(" That's not a valid number. Please try again.")

        
        guesses_taken += 1
        
        if guess == secret_number:
            print(f" **Congratulations!** You guessed the number {secret_number} in {guesses_taken} attempts!")
            return # End the function/game
        elif guess < secret_number:
            print(" Too low. Try again.")
        else:
            print(" Too high. Try again.")
    
    print("-" * 20)
    print(f"Game Over. You ran out of guesses.")
    print(f"The number I was thinking of was **{secret_number}**.")

# Run the game
number_guessing_game()