import os

# --- TESSERACT CONFIGURATION ---
# Path to Tesseract executable (change if necessary)
TESSERACT_CMD = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# --- SUDOKU GRID COORDINATES ---
# You can use get_coords.py to find these values
GRID_START_X = 20
GRID_START_Y = 210
GRID_WIDTH = 408
GRID_HEIGHT = 411

# --- GAME SETTINGS ---
# Delay between inputs (in seconds)
INPUT_DELAY = 0.05

# Directory for storing digit templates
TEMPLATES_DIR = "digit_templates"

# Create templates directory if it doesn't exist
if not os.path.exists(TEMPLATES_DIR):
    os.makedirs(TEMPLATES_DIR)
