import pynput
from pynput.keyboard import Listener, Key

def key_pressed(key): 
    print("{0} is pressed".format(key))

def key_released(key):
    if key == Key.esc:
        return False

with Listener(on_press=key_pressed, on_release=key_released) as listener:
    listener.join()
