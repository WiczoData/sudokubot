import pyautogui
import time

print("\n--- COORDINATE FINDER TOOL ---")
print("This script helps you find the coordinates for the bot.")

print("\nSTEP 1: Find the TOP-LEFT corner of the Sudoku grid.")
print("Hover your mouse there and press ENTER.")
input("Waiting for ENTER... ")
x1, y1 = pyautogui.position()
print(f"-> Saved start: X={x1}, Y={y1}")

print("\nSTEP 2: Find the BOTTOM-RIGHT corner of the Sudoku grid.")
print("Hover your mouse there and press ENTER.")
input("Waiting for ENTER... ")
x2, y2 = pyautogui.position()
print(f"-> Saved end: X={x2}, Y={y2}")

width = x2 - x1
height = y2 - y1

print("\n--- COPY THE FOLLOWING DATA TO config.py ---")
print(f"GRID_START_X = {x1}")
print(f"GRID_START_Y = {y1}")
print(f"GRID_WIDTH = {width}")
print(f"GRID_HEIGHT = {height}")
print("----------------------------------------")

print("\nTo confirm, I will now draw a frame around the detected area.")
print("Do not move your mouse for a moment...")
time.sleep(1)

try:
    pyautogui.moveTo(x1, y1, duration=0.5)
    pyautogui.dragTo(x2, y1, duration=0.5, button='left')
    pyautogui.dragTo(x2, y2, duration=0.5, button='left')
    pyautogui.dragTo(x1, y2, duration=0.5, button='left')
    pyautogui.dragTo(x1, y1, duration=0.5, button='left')
    print("\nFrame drawn! If it matches the grid, the data is correct.")
except Exception as e:
    print(f"\nFailed to draw frame (maybe lack of permissions?): {e}")

input("\nPress Enter to close...")
