import pyautogui
import math
import time

radius = 200

print("Place cursor at center. Starting in 2 seconds...")
time.sleep(2)

center_x, center_y = pyautogui.position()
print(f"Center: ({center_x}, {center_y})")

pyautogui.moveTo(center_x + radius, center_y, duration=0.05)
pyautogui.moveTo(center_x, center_y, duration=0.05)

pyautogui.moveTo(center_x + radius, center_y)
pyautogui.mouseDown(button="left")

for angle in range(0, 361, 6):
    x = center_x + radius * math.cos(math.radians(angle))
    y = center_y + radius * math.sin(math.radians(angle))
    pyautogui.moveTo(x, y, duration=0.001)

pyautogui.mouseUp(button="left")
print("Circle complete!")