RANDOM_RANGE= ((1,500))
min,max=RANDOM_RANGE
import random

def generate_number():
    return random.randint(min,max)

def check_guess(guess, secret_number):
    if guess < secret_number:
        return 'Too low! :c'
    if guess > secret_number:
        return 'Too high! :c'
    else:
        return 'Correct uwu'

def play_game():
    secret_number= generate_number()
    print(f'welcome to the: guess the number game')
    print(f'guess the number between {RANDOM_RANGE[0]} and {RANDOM_RANGE[1]}')

    while True:
        print('pick a number or "q" to exit')
        user= input('number')

        if user == 'q':
            break
        if not user.isdigit():
            print('this is not a valid number. Try again')
        
        guess= int(user)

        if not (RANDOM_RANGE[0] <=guess <= RANDOM_RANGE[1]):
            print(f'Please pick a number between{RANDOM_RANGE[0]} and {RANDOM_RANGE[1]}')

        result= check_guess(guess, secret_number)
        print(result)

        if result == 'Correct uwu':
            break
def main_menu():
    while True:
        print('Main menu :3')
        print('1.- Play')
        print('q.- Exit')

        choice= input('select an option: ')

        if choice == '1':
            play_game()
        if choice == 'q':
            print('See ya! Thank u')
            break
        else:
            print('Invalid option. Try again')

if __name__=="__main__":
    main_menu()

