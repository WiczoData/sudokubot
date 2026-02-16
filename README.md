# Sudoku Bot

A Python-based Sudoku solver that automates the game by detecting the grid, solving it, and inputting the numbers.

## Features

*   **Screen Detection**: Automatically scans the screen for the Sudoku grid.
*   **OCR (Optical Character Recognition)**: Uses Tesseract OCR and template matching to recognize digits.
*   **Solver**: Uses a backtracking algorithm to solve the puzzle.
*   **Auto-Input**: Automatically types the solution into the grid.

## Requirements

*   Python 3.x
*   [Tesseract-OCR](https://github.com/UB-Mannheim/tesseract/wiki) installed and added to PATH (or configure path in `config.py`).

## Installation

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
    *(Create a `requirements.txt` if not present: `pyautogui`, `opencv-python`, `numpy`, `pytesseract`, `keyboard`)*

3.  Ensure Tesseract is installed.

## Configuration

1.  **Find Coordinates**: Run `get_coords.py` and follow the on-screen instructions to get the coordinates of your Sudoku grid.
    ```bash
    python get_coords.py
    ```
2.  **Update Config**: Open `config.py` and update the `GRID_START_X`, `GRID_START_Y`, `GRID_WIDTH`, and `GRID_HEIGHT` values with those obtained from `get_coords.py`.
3.  **Tesseract Path**: If your Tesseract installation is not in the default location, update `TESSERACT_CMD` in `config.py`.

## Usage

1.  Open your Sudoku game.
2.  Run the bot:
    ```bash
    python main.py
    ```
3.  The bot will scan the grid, solve it, and start inputting numbers.
4.  **Stop**: Press `=` at any time to stop the bot.

## Notes

*   The bot saves recognized digit templates in `digit_templates/` to improve speed and accuracy over time.
*   Ensure the game window is visible and not obscured during operation.
