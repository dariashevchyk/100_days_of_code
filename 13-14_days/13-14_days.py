import random
from data_for_day_14 import data
import os
def format_account(account):
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description}, from {country}"
def check_answer(guess, a_followers, b_followers):
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"
def main():
    score =0
    game_should_continue = True
    account_a = random.choice(data)
    while game_should_continue:
        account_b = random.choice(data)
        while account_a == account_b:
            account_b = random.choice(data)
        print(f"Compare A: {format_account(account_a)}\n against B: {format_account(account_b)}")
        guess = input("Who has more followers? Type 'a' or 'b': ").lower()
        followers_a = account_a["follower_count"]
        followers_b = account_b["follower_count"]
        if check_answer(guess, followers_a, followers_b):
            score = score + 1
            account_a = account_b
            print(f"You're right! Current score: {score}")
            os.system('cls' if os.name == 'nt' else 'clear')
        else:
            print(f"Sorry, that's wrong. Final score: {score}")
            game_should_continue = False
main()


