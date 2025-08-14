import time
import pyautogui

pyautogui.PAUSE = 2

print("Olá Mundo")
time.sleep(1)

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.write("https://www.youtube.com/@KRAQUELOWGAMES")
pyautogui.press("enter")
pyautogui.sleep(5)