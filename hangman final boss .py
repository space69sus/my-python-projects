#credits :space69sus
import sys
#importing sys library to stop program execution and stuff

import random
#importing random library to choose a random number

with open("english3.txt", "r") as file:
#making able to access the file english3.txt 

    words = file.read().splitlines()
    #making python read the file and split the words.

list(words)
#making the contents into a list

random_no = random.randint(0, len(words))
#taking a random index from the list

random_word = words[random_no]
#taking the word at the random index

lenght_of_random_word = len(random_word)
#deciding to choose or drop the word based on the word length

while lenght_of_random_word < 5:
#choosing another word when the word length is less than 5 and repeating if it is still less than 5

    random_no = random.randint(0, lenght_of_random_word+1)
    #taking another index from the list

    random_word = words[random_no]   
    #choosing random word again

lives = 9
#giving the user 9 lives to guess the word

losers_bracket = []
#making a list to put the failed letters in 

placeholder = ["_"]*lenght_of_random_word
#making a list of underscores to represent the letters in the word

while lives != 0:
#thinks to print when you have a life left
        print("guess the word by typing a random letter ")
        #telling the user to guess the word by typing a letter

        no_lives = print(f"you have {lives} lives to guess the word") 
        #the number of lives left to guess the word

        print(f'this list represents the secret word \n {placeholder} the letter will appear at the respective position when you guess right')
        #telling the user that this list represents the no of letters and position of matching letters in the word

        print(f'this is the losers bracket its where all of the failed words are kept: {losers_bracket}')
        #telling the user that this list houses the failed letters

        letter= (input("enter the letter you think is in the word: ")).lower()
        #taking the letter input from the user and converting it to lower case

        while len(letter) != 1 or letter.isalpha() == False:
        #making the user stuck in a while loop if the s=conditions arent met
        #things to do when the user inputs more than one letter or a number or a symbol

            print("Invalid input! Please enter exactly ONE letter (no numbers or symbols).")
            #telling the user that the input is invalid and to enter a single letter(no numbers or symbols)

            letter = input("enter the letter you think is in the word: ").lower()
            #taking the input again

            if letter.isalpha() and len(letter) == 1:
            #checking if the letter is alphabet and only one

                break
                #breaking the loop to continue the program if the input is valid

        if letter in random_word:
        #cotinuing the program if the letter is in the word

            positions = [x for x, character in enumerate(random_word) if character == letter]
            #finding the positions where the letter appears in the list

            for index in positions:
            #making a for loop 

                placeholder[index] = letter
                #replacing the underscore with the letter at the respective position in the placeholder list

            if "_" not in placeholder:
            #what to do when the all underscores are replaced with letters 

                print(f'congratulations you guessed the word {random_word} correctly')
                #telling the user that they guessed the word correctly

                print(placeholder)
                #printing the placeholder list with the letters in it
                sys.exit()   
                #exiting the program when the user guesses the word correctly

            print(placeholder)
            #printing the placeholder list with the letters in it

            print('the letter you guessed was actually in the word')  
            #telling the user that the letter they guessed was actually in the word   
             
        else:
        #what to do when the letter is not in the word

            losers_bracket.append(letter)
            #adding the letter to the losers bracket list when the letter is not in the word

            print('sorry the letter you guessed was not in the word it has been transferred to the losers bracket')
            #telling the user that the letter they guessed was not in the word and has been added to the losers bracket
        
            print(losers_bracket)
            #printing the losers bracket list with the failed letters in it
            lives=lives-1 
            #taking a life
            if lives ==8:
            #what to print when the user has 8 lives left

                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')

            elif lives==7:
            #what to print when the user has 7 lives left

                print('  _____________')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')

            elif lives==6:
            #what to print when the user has 6 lives left

                print('  _____________')
                print('  |            |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')

            if lives==5:
            #what to print when the user has 5 lives left

                print('  _____________')
                print('  |           _|_')
                print('  |          |   |')
                print('  |          |___|')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')

            elif lives==4:
            #what to print when the user has 4 lives left

                print('  _____________')
                print('  |           _|_')
                print('  |          |   |')
                print('  |          |___|')
                print('  |            |')
                print('  |')
                print('  |')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')

            elif lives==3:
            #what to print when the user has 3 lives left

                print('  _____________')
                print('  |           _|_')
                print('  |          |   |')
                print('  |          |___|')
                print('  |            |')
                print('  |           / \\')
                print('  |          /   \\')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')

            elif lives==2: 
            #what to print when the user has 2 lives left

                print('  _____________')
                print('  |           _|_')
                print('  |          |   |')
                print('  |          |___|')
                print('  |            |')
                print('  |           /|\\')
                print('  |          / | \\')
                print('  |')
                print('  |')
                print(' / \\')
                print('/   \\')   

            if lives==1:
            #what to print when the user has 1 life left
        
                print('  _____________')
                print('  |           _|_')
                print('  |          |   |')
                print('  |          |___|')
                print('  |            |')
                print('  |           /|\\')
                print('  |          / | \\')
                print('  |           / \\')
                print('  |          /   \\')
                print(' / \\')
                print('/   \\')            

            elif lives==0:
            #what to print when the user has 0 lives left
                print('  _____________')
                print('  |           _|_')
                print('  |          |x x|')
                print('  |          |___|')
                print('  |            |')
                print('  |           /|\\')
                print('  |          / | \\')
                print('  |           / \\')
                print('  |          /   \\')               
                print(' / \\')
                print('/   \\')     

                print('you lost, lol!')
                #telling the user that they lost the game
                print(placeholder)
                #printing the placeholder list with the letters in it
                print(f'the word was {random_word}')
                #telling the user what the word was
                sys.exit()
                #exiting the program when the user loses the game
# NOTE TO FUTURE SELF : WELL DONE BRO






    



    