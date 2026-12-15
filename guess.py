import random
#importing random library


random_no = random.randint(1,100)
#getting a random number
print(random_no)
while True:
#starting a while loop so it doesnt end till the user enters the correct number
    no_of_guesses = 0
    
    guess = int(input("enter your guess:"))
    #making the user enter a guess


    print("higher" if guess < random_no else "lower" if guess > random_no else "you guessed it right")
    #printing higher or lower depending on the guess

    no_of_guesses += 1
    #increasing  the number of guesses by 1 every time the user enters a guess
    
    print(f'you have guessed {no_of_guesses} times')
    #telling the user how many times they have guessed
    
    if guess == random_no:
        #what happens if the user guesses the number correctly

        print(f'you guessed the number in {no_of_guesses} tries')
        #telling the use how many times they tried before guessing the number correctly

 
        break
        #breaking the cycle if the user guesses correctly
        
        
