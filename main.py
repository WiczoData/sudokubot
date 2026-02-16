import pyautogui
import cv2
import numpy as np
import pytesseract
import keyboard
import time
import threading
import os
import config

pytesseract.pytesseract.tesseract_cmd = config.TESSERACT_CMD

CELL_WIDTH = config.GRID_WIDTH // 9
CELL_HEIGHT = config.GRID_HEIGHT // 9

running = True
error_detected = False

def kill_switch_listener():
    global running
    keyboard.wait('=')
    print("\n[!] KILL SWITCH TRIGGERED")
    running = False

def recognize_digit(cell_img):
    gray = cell_img if len(cell_img.shape) == 2 else cv2.cvtColor(cell_img, cv2.COLOR_BGR2GRAY)
    
    _, thresh = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY_INV)
    
    if cv2.countNonZero(thresh) < 20:
        return 0
    
    for digit in range(1, 10):
        path = f"{config.TEMPLATES_DIR}/{digit}.png"
        if os.path.exists(path):
            template = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if template is not None:
                template = cv2.resize(template, (40, 40))
                cell_resized = cv2.resize(thresh, (40, 40))
                
                score = cv2.matchTemplate(cell_resized, template, cv2.TM_CCOEFF_NORMED)[0][0]
                if score > 0.7:
                    return digit
    
    try:
        text = pytesseract.image_to_string(thresh, config='--psm 10 -c tessedit_char_whitelist=123456789').strip()
        if text.isdigit():
            return int(text)
    except:
        pass
    
    return 0

def get_screen_grid():
    try:
        screenshot = pyautogui.screenshot(region=(config.GRID_START_X, config.GRID_START_Y, config.GRID_WIDTH, config.GRID_HEIGHT))
        img = np.array(screenshot)
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        
        grid = []
        for r in range(9):
            row = []
            for c in range(9):
                x1 = c * CELL_WIDTH + 5
                y1 = r * CELL_HEIGHT + 5
                x2 = x1 + CELL_WIDTH - 10
                y2 = y1 + CELL_HEIGHT - 10
                
                cell = gray[y1:y2, x1:x2]
                digit = recognize_digit(cell)
                row.append(digit)
            grid.append(row)
        
        count = sum(1 for r in grid for c in r if c != 0)
        print(f"\n[+] Detected {count} digits")
        for row in grid:
            print(f"  {row}")
        
        return grid
    except Exception as e:
        print(f"[ERROR] Scanning: {e}")
        return None

def is_valid(grid, row, col, num):
    for x in range(9):
        if grid[row][x] == num:
            return False
    
    for x in range(9):
        if grid[x][col] == num:
            return False
    
    start_row = 3 * (row // 3)
    start_col = 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False
    
    return True

def solve_sudoku(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                for num in range(1, 10):
                    if is_valid(grid, i, j, num):
                        grid[i][j] = num
                        if solve_sudoku(grid):
                            return True
                        grid[i][j] = 0
                return False
    return True

def fill_solution(original, solved):
    global running, error_detected
    
    print(f"\n[!] Starting input...")
    print(f"[*] Press '=' within 2 seconds to abort")
    time.sleep(2)
    
    filled = 0
    
    for row in range(9):
        for col in range(9):
            if not running:
                print("\n[!] Aborted!")
                return False
            
            if original[row][col] == 0:
                num = solved[row][col]
                
                if not is_valid(original, row, col, num):
                    print(f"\n[!] ERROR: {num} at [{row},{col}] is invalid!")
                    error_detected = True
                    return False
                
                x = config.GRID_START_X + col * CELL_WIDTH + CELL_WIDTH // 2
                y = config.GRID_START_Y + row * CELL_HEIGHT + CELL_HEIGHT // 2
                
                pyautogui.click(x, y, interval=0.05)
                pyautogui.write(str(num), interval=0.02)
                time.sleep(config.INPUT_DELAY)
                
                original[row][col] = num
                filled += 1
                
                print(f"\r[+] Filled {filled}/81", end="", flush=True)
    
    print(f"\n\n[✓] DONE! Filled {filled} numbers.")
    return True

def main():
    global running
    
    print("="*60)
    print("=== SUDOKU BOT ===")
    print("="*60)
    print("Press '=' to stop")
    print("="*60)
    
    threading.Thread(target=kill_switch_listener, daemon=True).start()
    
    print("\nStarting in 3 seconds...")
    time.sleep(3)
    
    while running:
        print("\n[1/3] Scanning grid...")
        grid = get_screen_grid()
        
        if not grid:
            print("[-] Scan failed, retrying...")
            time.sleep(1)
            continue
        
        print("\n[2/3] Validating grid...")
        valid = True
        
        for i in range(9):
            row = [x for x in grid[i] if x != 0]
            if len(row) != len(set(row)):
                print(f"[-] Error in row {i}")
                valid = False
                break
            
            col = [grid[r][i] for r in range(9) if grid[r][i] != 0]
            if len(col) != len(set(col)):
                print(f"[-] Error in column {i}")
                valid = False
                break
        
        if not valid:
            print("[-] Grid has errors, rescanning...")
            time.sleep(1)
            continue
        
        print("\n[3/3] Solving...")
        solved = [row[:] for row in grid]
        
        if solve_sudoku(solved):
            print("[+] Solved!")
            
            print("\nSolution:")
            for row in solved:
                print(f"  {row}")
            
            if fill_solution(grid, solved):
                print("\n[✓] SUCCESS!")
                running = False
                break
        else:
            print("[-] Could not solve")
            print("[*] Check digit detection")
            time.sleep(2)
    
    pyautogui.moveTo(0, 0)
    print("\nFinished.")

if __name__ == "__main__":
    pyautogui.FAILSAFE = True
    main()
