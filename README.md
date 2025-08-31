Tic Tac Toe with AI

A Python-based Tic Tac Toe game where you can play against an AI.
The AI is designed at a medium difficulty level — it sometimes plays optimally using Minimax and sometimes plays randomly, making the game both fun and challenging.

✨ Features

👨 Human vs 🤖 AI gameplay

📜 Clear board display with positions (1–9)

🏆 Winner detection (rows, columns, diagonals)

🔁 Detects draws automatically

🎲 Medium AI:

50% chance to play randomly (easy moves)

50% chance to use Minimax (perfect play)

🛠️ Tech Stack

Python 3

Math & Random modules for AI logic

🚀 How to Run

Save the code in a file named tictactoe.py

Open a terminal in the same folder

Run the game:

python tictactoe.py

📌 Rules

The board is numbered 1–9 like this:

1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9


You are X

AI is O

Enter a number (1–9) to place your move

🎯 Example Gameplay
Welcome to Tic Tac Toe! (AI)
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9

Do you want to start first? (y/n): y
Enter your move (1-9): 5
1 | 2 | 3
--+---+--
4 | X | 6
--+---+--
7 | 8 | 9

AI is making a move...
1 | O | 3
--+---+--
4 | X | 6
--+---+--
7 | 8 | 9

📚 Future Improvements

Add difficulty levels (Easy, Medium, Hard)

Create a GUI version using Tkinter or Pygame

Show scoreboard for multiple matches

Support two human players

👨‍💻 Author

Created by [Your Name] using Python 🐍
