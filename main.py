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

