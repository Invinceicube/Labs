import random
random_number = random.randint(1, 10)
guess_amount = 0
player_name = input("what is your name:")
print(f"hello {player_name} guess a number between 1 and 10")
while guess_amount < 3:
    current_guess = int(input("enter your guess"))
    guess_amount = guess_amount + 1
    if current_guess==random_number:
        print(player_name,"you won!")
        break
    elif current_guess < random_number:
        print("too low")
    else:
        print("too high")
if current_guess != random_number:
    print("game over, the number was",random_number)