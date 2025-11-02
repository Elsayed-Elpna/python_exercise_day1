import random

while True:
    number = random.randint(1, 100)
    attempts = 7
    guess_count = 0
    print("7 attempts.")
    print(number)

    while guess_count < attempts:
        user_input = input(f"Attempt {guess_count + 1} - Your guess: ")
        if not user_input.isdigit():
            print("type number only")
            continue
        guess = int(user_input)
        if guess < 1 or guess > 100:
            print(" type  1 and 100")
            continue
        if guess < number:
            print("low")
            guess_count += 1
        elif guess > number:
            print("high")
            guess_count += 1
        else:
            print(f"Cong u hit right number")
            break

    play_again = input(" y/n for play again  ").lower()
    if play_again != "y":
        print(" ty for play")
        break
