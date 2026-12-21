import random

comp = random.randint(1, 10)
tries = 0

while True:
    raw = input("Enter a number between 1 and 10 (press 'q' to quit): ").strip().lower()

    if raw == "q":
        print("Quitting...")
        break

    num = int(raw)
    tries += 1

    if num == comp:
        print(f"You guessed right! It was {num}.")
        break
    else:
        print(f"Wrong! Try again. (Your guess: {num})")

print(f"Game over. The number was {comp}.")
print(f"You took {tries} tries!")