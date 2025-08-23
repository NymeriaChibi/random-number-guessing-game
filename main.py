RANDOM_RANGE= (1,500)

def generate_number():
    return random.randint(RANDOM_RANGE)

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

        if not (RANDOM_RANGE[0] <=guess <= RANDOM_RANGE[1])
        print(f'Please pick a number between{RANDOM_RANGE[0] and {RANDOM_RANGE[1]}')

        result= check_guess(guess, secret_number)
        print(result)

        if result == 'Correct uwu':
            break
def main_menu():


