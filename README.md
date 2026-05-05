# Chess Game

A fully functional chess game implemented in Python using the Pygame library. This project features a complete implementation of chess rules including all standard moves, special rules like castling and en passant, and game end conditions.

## Features

- **Complete Chess Rules**: Implements all standard chess piece movements and rules
- **Special Moves**: Castling, en passant, pawn promotion
- **Game States**: Check, checkmate, stalemate detection
- **Visual Interface**: Clean Pygame-based GUI with piece images
- **Move Validation**: Only legal moves are allowed
- **Captured Pieces Display**: Shows captured pieces on the side
- **Game Over Screen**: Displays winner and reason for game end
- **Restart Functionality**: Ability to restart the game

## Requirements

- Python 3.6 or higher
- Pygame library

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install pygame
   ```
3. Ensure all image assets are in the `assets/images/` directory

## Usage

Run the game by executing:

```bash
python main.py
```

## Controls

- **Mouse Click**: Select a piece and then click on a valid square to move
- **Forfeit Button**: Click the "FORFEIT" button in the bottom-right to quit the game
- **Game Over**: When the game ends, click "RESTART" to play again or "QUIT" to exit

## Game Rules

The game follows standard chess rules:

- Pieces move according to their traditional rules
- Kings are in check when attacked
- Checkmate ends the game when the king is in check and has no legal moves
- Stalemate results in a draw when the king is not in check but has no legal moves
- Castling is allowed under standard conditions
- En passant captures are supported
- Pawns promote to queens when reaching the opposite end

## Project Structure

- `main.py`: Main game loop and event handling
- `chess_logic.py`: Game logic, move validation, and rule checking
- `chess_constants.py`: Game constants, piece setup, and image loading
- `chess_ui.py`: User interface drawing functions
- `assets/images/`: Chess piece images

## Dependencies

- Pygame: For graphics and user input handling

## License

This project is open source. Feel free to use and modify as needed.

## Author

Created as a Python chess implementation project.
