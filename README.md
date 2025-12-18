# Hungry Snake

A competitive Python Snake game featuring dual-player mode, real-time speed adjustment, and AABB collision detection, built with `tkinter`.

## Features

- **Double Player Mode**: Support for two players competing simultaneously on the same screen. Player 1 uses Arrow keys, and Player 2 uses WASD.
- **Real-time Speed Adjustment**: Players can accelerate their snakes in real-time by holding the speed-up key (`Space` for Player 1, `Shift` for Player 2), adding a strategic layer to the gameplay.
- **Customizable Appearance**: Options to choose background colors and snake colors before starting the game.
- **Score Tracking**: Tracks current and highest scores for both players.

## Algorithm Implementation

### AABB Collision Detection
The game utilizes **Axis-Aligned Bounding Box (AABB)** collision detection to handle interactions between objects (snakes, food, and walls). 
- **Implementation**: The `isRectangleInterset` function in `gameFuction.py` calculates whether the bounding boxes of two entities overlap.
- **Usage**: This algorithm is used for:
  - **Eating Food**: Checking if the snake's head overlaps with an apple (`isEatAplle`).
  - **Self/Opponent Collision**: Checking if a snake collides with its own body or the opponent's body (`isHitSnackBody`, `isCollision`).
  - **Wall Collision**: Detecting if the snake goes out of bounds (`ifOverEdge`).

### Game Loop
The game operates on a custom game loop using `tkinter`'s event scheduling:
- **Mechanism**: The loop is maintained via `root.after()`, which schedules the `update_snack` functions to run repeatedly after a set delay (`Setting.game_fame`).
- **Dynamic Framerate**: The delay (frame rate) can be modified dynamically (e.g., from 60ms to 30ms) when a player triggers the speed-up event, allowing for smooth, variable-speed gameplay.

## Code Structure

The project is structured around a modular design separating state, logic, and rendering:

### Snake Entity
- **Implementation**: The Snake is not a single class instance but is managed through the `Setting` class and `gameFuction` module.
- **State**: `Setting.py` holds the snake's state, including its body coordinates (`snack_location`), direction, score, and lives.
- **Behavior**: `gameFuction.py` contains the logic for movement (`update_movement`), growth, and collision handling.

### Food Entity
- **Implementation**: Managed by the `Apple` module.
- **State**: Stores global variables for apple size, count (`apple_num`), and a list of current apple coordinates (`apple_list`).
- **Logic**: Generation and consumption logic is handled in `gameFuction.py` (`getApple`, `afterEatApple`).

### GameBoard Class
- **Class**: `Maps` (in `Map.py`).
- **Inheritance**: Inherits from `tkinter.Canvas`.
- **Responsibility**: Handles the rendering of the game state. It features a `draw()` method that iterates through the snake and apple positions to render them on the canvas each frame.

## Requirements

- Python 3.x
- tkinter (usually included with Python)

## How to Run

1. Clone the repository.
2. Run `Main.py`:
   ```bash
   python Main.py
   ```

