# Space Evader

A 2D arcade space-dodging and star-collecting game built with **Python** and **Pygame Zero (`pgzero`)**.

<p align="center">
<img width="790" height="624" alt="Screenshot 2026-12-24 232611" src="https://github.com/user-attachments/assets/bcdab9ed-6931-4225-8bf3-d7a66445c54e" />
  
</p>


## Gameplay
- Move your spaceship left and right to catch falling stars (`+10` points).
- Dodge the incoming meteors—getting hit costs 1 life (you start with 3 lives).
- The game speed increases automatically every 50 points!

## Features
- **Custom 2D Sprites**: Uses spaceship, star, and meteor graphics rendered with Pygame Zero `Actor` objects.
- **Progressive Difficulty**: Falling speed scales dynamically as your score climbs.
- **Score & Lives System**: Real-time score tracking and instant game-over state with quick restart.

## Controls
- **Left Arrow (`←`)**: Move Left
- **Right Arrow (`→`)**: Move Right
- **`R` key**: Restart the game after Game Over

## How to Run Locally
1. Make sure **Python 3** is installed on your computer.
2. Install **Pygame Zero**: `pip install pgzero`
3. Download this repository (keep the `images` folder in the same directory as `space_evader.py`), then run: `pgzrun space_evader.py`
