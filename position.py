import pyautogui
import time

print("Please hover your mouse over the chat input box and hold it there...")
time.sleep(3)

# Get the current mouse position
x, y = pyautogui.position()
print(f"Your chat box coordinates are X: {x}, Y: {y}")