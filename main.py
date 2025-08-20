import random
from art import logo,vs
from game_data import data

def random_account():
    return random.choice(data)

def format_account(account):
    return f"{account['name']}, a {account['description']}, from {account['country']}."

def check_answer(guess,a_followers,b_followers):
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"

def game():
    score = 0
    account_a = random_account()
    account_b = random_account()
    while account_a == account_b:
        account_b = random_account()

    game_in_play = True

    while game_in_play:
        print(logo)
        print("Compare A: "+ format_account(account_a))
        print(vs)
        print("Compare B: "+ format_account(account_b))

        user_guess = input("Who has more followers? Type 'A' or 'B': ").lower()

        follower_count_a = account_a["follower_count"]
        follower_count_b = account_b["follower_count"]

        is_correct = check_answer(user_guess,follower_count_a,follower_count_b)

        if is_correct:
            score += 1
            print(f"You're right! Current score: {score}.")
            account_a = account_b
            account_b = random_account()
            while account_a == account_b:
                account_b = random_account()
        else:
            game_in_play = False
            print(f"Sorry, that's wrong. Final score : {score}.")
game()
