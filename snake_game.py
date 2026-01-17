#!/usr/bin/env python3
"""
Snake Game - A classic terminal-based Snake game
Use arrow keys to control the snake, eat food to grow and increase your score!
"""

import curses
import random
from enum import Enum
from collections import deque
from typing import Tuple, List

class Direction(Enum):
    """Enum for movement directions"""
    UP = (-1, 0)
    DOWN = (1, 0)
    LEFT = (0, -1)
    RIGHT = (0, 1)

class SnakeGame:
    """Main Snake Game class"""

    def __init__(self, width: int = 40, height: int = 20):
        self.width = width
        self.height = height
        self.snake: deque = deque([(height // 2, width // 2)])
        self.direction = Direction.RIGHT
        self.food = self._generate_food()
        self.score = 0
        self.game_over = False
        self.speed = 150  # milliseconds between moves

    def _generate_food(self) -> Tuple[int, int]:
        """Generate food at a random position not occupied by the snake"""
        while True:
            food = (random.randint(1, self.height - 2),
                   random.randint(1, self.width - 2))
            if food not in self.snake:
                return food

    def change_direction(self, new_direction: Direction):
        """Change snake direction, preventing 180-degree turns"""
        opposite_directions = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT
        }

        if new_direction != opposite_directions[self.direction]:
            self.direction = new_direction

    def move(self) -> bool:
        """Move snake one step. Returns True if game continues, False if game over"""
        if self.game_over:
            return False

        # Calculate new head position
        head_y, head_x = self.snake[0]
        dy, dx = self.direction.value
        new_head = (head_y + dy, head_x + dx)

        # Check wall collision
        if (new_head[0] <= 0 or new_head[0] >= self.height - 1 or
            new_head[1] <= 0 or new_head[1] >= self.width - 1):
            self.game_over = True
            return False

        # Check self collision
        if new_head in self.snake:
            self.game_over = True
            return False

        # Add new head
        self.snake.appendleft(new_head)

        # Check if food is eaten
        if new_head == self.food:
            self.score += 10
            self.food = self._generate_food()
            # Increase speed slightly (cap at 50ms)
            self.speed = max(50, self.speed - 5)
        else:
            # Remove tail if no food eaten
            self.snake.pop()

        return True

    def get_state(self) -> dict:
        """Return current game state"""
        return {
            'snake': list(self.snake),
            'food': self.food,
            'score': self.score,
            'game_over': self.game_over,
            'speed': self.speed
        }

def draw_game(stdscr, game: SnakeGame):
    """Draw the game state on the screen"""
    stdscr.clear()

    # Draw border
    for y in range(game.height):
        for x in range(game.width):
            if y == 0 or y == game.height - 1 or x == 0 or x == game.width - 1:
                stdscr.addch(y, x, '#')

    # Draw snake
    for i, (y, x) in enumerate(game.snake):
        if i == 0:
            stdscr.addch(y, x, 'O', curses.color_pair(1))  # Head
        else:
            stdscr.addch(y, x, 'o', curses.color_pair(2))  # Body

    # Draw food
    food_y, food_x = game.food
    stdscr.addch(food_y, food_x, '*', curses.color_pair(3))

    # Draw score
    score_text = f" Score: {game.score} | Length: {len(game.snake)} "
    stdscr.addstr(0, 2, score_text, curses.color_pair(4))

    # Draw game over message
    if game.game_over:
        msg = " GAME OVER! Press 'r' to restart or 'q' to quit "
        y = game.height // 2
        x = (game.width - len(msg)) // 2
        stdscr.addstr(y, x, msg, curses.color_pair(5))

    stdscr.refresh()

def main(stdscr):
    """Main game loop"""
    # Initialize colors
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)   # Snake head
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)   # Snake body
    curses.init_pair(3, curses.COLOR_RED, curses.COLOR_BLACK)     # Food
    curses.init_pair(4, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # Score
    curses.init_pair(5, curses.COLOR_WHITE, curses.COLOR_RED)     # Game over

    # Setup
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(True)  # Non-blocking input
    stdscr.timeout(100)

    game = SnakeGame()

    # Key mappings
    key_direction_map = {
        curses.KEY_UP: Direction.UP,
        curses.KEY_DOWN: Direction.DOWN,
        curses.KEY_LEFT: Direction.LEFT,
        curses.KEY_RIGHT: Direction.RIGHT,
        ord('w'): Direction.UP,
        ord('s'): Direction.DOWN,
        ord('a'): Direction.LEFT,
        ord('d'): Direction.RIGHT,
    }

    # Draw initial state
    draw_game(stdscr, game)

    # Main game loop
    last_move = 0
    while True:
        key = stdscr.getch()
        current_time = curses.napms(0) if hasattr(curses, 'napms') else 0

        # Handle input
        if key == ord('q'):
            break
        elif key == ord('r') and game.game_over:
            game = SnakeGame()
            last_move = 0
        elif key in key_direction_map and not game.game_over:
            game.change_direction(key_direction_map[key])

        # Update game state
        if not game.game_over:
            stdscr.timeout(game.speed)
            if not game.move():
                draw_game(stdscr, game)

        # Draw
        draw_game(stdscr, game)

if __name__ == '__main__':
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        print("\nThanks for playing!")
    except Exception as e:
        print(f"Error: {e}")
        raise
