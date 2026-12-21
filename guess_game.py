import random

comp = random.randint(1, 100)
tries = 0

while True:
    raw = input("Enter a number between 1 and 100 (press 'q' to quit): ").strip().lower()

    if raw == "q":
        print("Quitting...")
        break

    try:
        num = int(raw)
    except ValueError:
        print("Invalid! Try again.")
        continue

    tries += 1

    if num == comp:
        print(f"You guessed right! It was {num}.")
        z = input("Do you want to play again ('y' for yes and 'N' for no): ").strip().lower()
        if z == 'y':
            comp = random.randint(1, 100)
            tries = 0
            continue
        else:
            break
    elif num > comp:
        print("Your number is higher!")
    else:
        print("Your number is lower!")

print(f"Game over. The number was {comp}.")
print(f"You took {tries} tries!")