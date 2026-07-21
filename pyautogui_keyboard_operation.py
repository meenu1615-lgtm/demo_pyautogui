import pyautogui
import time
pyautogui.typewrite('Hello World!', interval=0.1)
#hotkeys
pyautogui.hotkey('ctrl', 'c') #stimulates pressing ctrl+c
pyautogui.hotkey('ctrl', 'v') #stimulates pressing ctrl+v
#pressing special keys
pyautogui.press('enter') #stimulates pressing enter key
pyautogui.press('tab') #stimulates pressing tab key
pyautogui.press('esc') #stimulates pressing shift key
#holdown keys
pyautogui.keyDown('shift') #stimulates pressing shift key down
pyautogui.typewrite('this is a uppercase text')
pyautogui.keyUp('shift') #stimulates releasing shift key