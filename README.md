# blackjack-python
🃏 Text-Based Blackjack Game
A terminal-based Blackjack game written in Python. Play against the dealer right in your terminal — no installation required!

🎮 Demo
========================================
Dealer's hand:
  K of Spades
  [Hidden Card]
  Score: 10 + ?

You's hand:
  7 of Hearts
  9 of Diamonds
  Score: 16

What do you want to do?
  1 - Hit
  2 - Stand
Your choice:

📋 Features

Standard 52-card deck, shuffled at the start of each game
Ace automatically counts as 1 or 11 (whichever is better for you)
Dealer follows standard rules: hits on 16 or below, stands on 17 or above
Dealer's second card stays hidden until it's their turn
Play multiple rounds in a row
Clean, easy-to-read terminal display


🚀 How to Run
Requirements: Python 3 (no extra libraries needed)
bashpython3 blackjack.py

🕹️ How to Play
ActionWhat it doesHitDraw another cardStandKeep your current hand and let the dealer play
Goal: Get as close to 21 as possible without going over. Beat the dealer's score to win!
Card values:

Number cards (2–10): face value
J, Q, K: 10 points
A: 1 or 11 (automatically chosen to help you)


📁 Project Structure
blackjack-python/
└── blackjack.py    # Main game file

🛠️ Built With

Python 3
random module (standard library)


