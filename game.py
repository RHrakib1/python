import random

def play_game():
    lucky_num = random.randint(1, 50)

    while True:
        user_number = int(input("Enter your number: "))
        if user_number == lucky_num:
            print("You Won. Game Over!!")
            break
        elif user_number > lucky_num:
            print("Too High")
        elif user_number < lucky_num:
            print("Too Low")

    print("Thank you for playing")

play_game()