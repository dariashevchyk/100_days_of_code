import random
def random_number():
    return random.randint(1,100)

def choose_difficulty():
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    while difficulty not in ["easy", "hard"]:
        print("Please type 'easy' or 'hard': ")
        difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if difficulty == "easy":
        return 10
    else:
       return 5
def calculate(attempts, answer, number):
    if answer < number:
        print("Too high")
        return attempts - 1
    else:
        print("Too low")
        return attempts - 1

def main():
    answer = random_number()
    print("Welcome to the Number Guessing Game!\n")
    print("I'm thinking of a number between 1 and 100.\n")
    lives = choose_difficulty()
    while lives > 0:
        print("You have " + str(lives) + " lives left.\n")
        try:
            number = int(input("Please enter a number: "))
        except ValueError:
            print("Please enter a number!")
            continue
        if number == answer:
            print("You got it!")
            return
        else:
            lives = calculate(lives, answer, number)
            if lives == 0:
                print("You've run out of attempts. You lose!")
                print(f"The number was: {answer}")
main()
