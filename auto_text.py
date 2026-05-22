import pyautogui
import pyperclip
import time

# Set a short delay for every action to ensure Windows processing keeps up
pyautogui.PAUSE = 0.5

# 1. Coordinate points for the Instagram chat box
CHAT_BOX_X = 0
CHAT_BOX_Y = 0

# 2. The message to be sent
base_message = "your text"

print("Copy-Paste System (Sending message every 5 minutes) has started...")
print("⚠️ Recommendation: Switch your computer keyboard layout to 'English (ENG)' for better stability.")

try:
    while True:
        # 1. Move mouse and click on the Instagram chat box
        pyautogui.click(CHAT_BOX_X, CHAT_BOX_Y)
        time.sleep(1) # Wait 1 second to ensure the window is focused
        
        # 2. Prepare the final message string
        full_message = f"{base_message}"
        
        # 3. Copy the message to the clipboard
        pyperclip.copy(full_message)
        time.sleep(0.5)
        
        # 4. Press Ctrl + V to paste the message into the chat box
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.5)
        
        # 5. Press Enter to send the message
        pyautogui.press('enter')
        
        print(f"Successfully sent: '{full_message}'")
        
        # Delay for 5 minutes (300 seconds) before the next execution
        time.sleep(300)

except KeyboardInterrupt:
    print("\nProgram stopped successfully.")