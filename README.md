Random Number Guessing Game
A command-line guessing game in Python. The computer picks a random number from 1 to 100, and you keep guessing until you get it right.

Features:
Random number between 1 and 100

Tells you if your guess is higher or lower

Unlimited tries; counts your attempts

Handles invalid input without crashing

Quit anytime with q

Play again after winning (new number, tries reset)

Requirements:
Python 3 (no extra packages)

Run:
bash
git clone https://github.com/jannatcodingal/project-2-random-number-guessing-game.git
cd project-2-random-number-guessing-game
python guess_game.py
How to Play
Enter a number from 1 to 100.

The game says Your number is higher! or Your number is lower!.

Keep guessing until you get it right.

After winning, enter y to play again or anything else to stop.

Enter q anytime to quit.

Example:
text
Enter a number between 1 and 100 (press 'q' to quit): 50
Your number is lower!
Enter a number between 1 and 100 (press 'q' to quit): 75
Your number is higher!
Enter a number between 1 and 100 (press 'q' to quit): 62
You guessed right! It was 62.
Do you want to play again ('y' for yes and 'N' for no): y
Enter a number between 1 and 100 (press 'q' to quit): q
Quitting...
Game over. The number was 62.
You took 3 tries!
