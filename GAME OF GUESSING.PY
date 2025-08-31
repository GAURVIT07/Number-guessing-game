import random



def number_guessing_game(player_name):
    print("\n" + "="*60)
    print(f"🎮 Welcome {player_name} to the Number Guessing Game!! 🎯") 
    ("It is a guessing game\n" \
    "The computer will secretly choose a number between 1 to 100\n" \
    "After each guess,the game will tell you instructions of (Too low) or (Too high) according to your guess🎯🎯\n" \
    "Try guessing until you guess it👍\n" \
    "After winning you can choose to exit or play again")
    
    print("="*60)

    # Difficulty Levels
    print("\nChoose Difficulty Level:")
    print("1. Easy (1-100) 🤓")
    print("2. Medium (1-150) 😎")
    print("3. Hard (1-250) 👑")

    choice = input("Enter 1/2/3: ")
    if choice == "1":
        upper = 100
    elif choice == "3":
        upper = 150
    else:
        upper = 250

    confidential_num = random.randint(1, upper)
    attempts = 0

    print(f"\nI have chosen a number between 1 and {upper}. Can you guess it?")
    print("="*60)

    while True:
        try:
            guess = int(input("👉 Enter your guess: "))
            attempts += 1

            if guess < confidential_num:
                print("⬇️ Too low! Try a higher number...")
            elif guess > confidential_num:
                print("⬆️ Too high! Try a lower number...")
            else:
                print(f"\n🏆🎊 Congratulations {player_name}!")
                print(f"You guessed the number {confidential_num} in {attempts} attempts 🎯")
                break

            # Give hint after every 5 wrong tries
            if attempts % 5 == 0:
                lower_hint = confidential_num - random.randint(1, 5)
                upper_hint = confidential_num + random.randint(1, 5)
                print(f"💡 Hint: The number is between {max(1, lower_hint)} and {min(upper, upper_hint)}")

        except ValueError:
            print("⚠️ Please enter a valid number!")

# Main Loop
print("\n✨✨ TEAM ENVISION AI ML PROJECT ✨✨")
player = input("Enter your name: ")

while True:
    number_guessing_game(player)
    choice = input("\nDo you want to play again? (yes/no): ").lower()
    if choice != "yes":
        print("Exiting Game...")
        print("🙏 Thanks for playing!! Goodbye 😇")
        break


