# Tic-Tac-Toe

This is a simple **Tic-Tac-Toe game** built using **Python** and **Tkinter** for the graphical user interface (GUI). It runs as a desktop application and allows two players to play locally on the same computer.

## Features
- Classic 3×3 Tic-Tac-Toe board  
- Two players: **X** and **O**  
- Visual player turn indicator  
- Automatic win detection (rows, columns, diagonals)  
- Winning tiles are highlighted in green  
- Draw detection  
- Score tracking for both players  
- Reset button to start a new round (scores are kept)

## How It Works
- Player **X** always starts first  
- Click an empty cell to place your mark  
- After each move, the game checks for:
  - A winner  
  - A draw  
- When the game ends, all buttons are disabled until reset  
- The **Reset** button clears the board but keeps the scores

## Requirements

- Python 3.x  
- Tkinter (included by default with most Python installations)

## How to Run

1. Save the file as `TicTacToe.py`  
2. Open a terminal or command prompt  
3. Run the program using:

```bash
python TicTacToe.py
