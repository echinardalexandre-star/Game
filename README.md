# Snake Game 🐍

A classic terminal-based Snake game implemented in Python with curses.

## Features

- Classic snake gameplay with smooth controls
- Progressive difficulty (speed increases as you eat)
- Score tracking and snake length display
- Colorful terminal graphics
- Support for both arrow keys and WASD controls
- Collision detection (walls and self)

## Requirements

- Python 3.6 or higher
- Unix-like system (Linux, macOS) or Windows with curses support

## Installation

No external dependencies required! The game uses Python's built-in `curses` library.

```bash
# Clone the repository
git clone <repository-url>
cd Game

# Make the game executable (optional)
chmod +x snake_game.py
```

## How to Play

Run the game:

```bash
python3 snake_game.py
```

### Controls

- **Arrow Keys** or **WASD**: Move the snake
  - ↑ / W: Move up
  - ↓ / S: Move down
  - ← / A: Move left
  - → / D: Move right
- **R**: Restart game (when game over)
- **Q**: Quit game

### Gameplay

- Control the snake to eat the food (red asterisks `*`)
- Each food eaten increases your score by 10 points
- The snake grows longer with each food eaten
- The game speeds up slightly as you progress
- Avoid hitting the walls or yourself
- Try to achieve the highest score possible!

## Game Elements

- `O` - Snake head (green)
- `o` - Snake body (green)
- `*` - Food (red)
- `#` - Wall/border

## Tips

- Plan your path ahead to avoid trapping yourself
- The game gets progressively faster, so be prepared!
- Use the entire play area to give yourself more room to maneuver
- Don't make sharp turns too quickly

## Future Enhancements

Potential features that could be added:

- Obstacles and different map layouts
- Power-ups (slow down time, shrink snake, etc.)
- High score persistence
- Difficulty levels
- Multiplayer mode
- Different game modes (survival, time trial, etc.)

## License

Free to use and modify for personal and educational purposes.

## Contributing

Feel free to fork this project and add your own features!
