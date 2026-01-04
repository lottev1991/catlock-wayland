#!/usr/bin/env python3
import evdev
from evdev import ecodes
import sys
import os

# CONFIGURATION
KEYBOARD_NAME = "YOUR_KEYBOARD_NAME_HERE" # Type your keyboard's exact name here (string format; case sensitive).

def get_keyboard():
    devices = [evdev.InputDevice(path) for path in evdev.list_devices()]
    for device in devices:
        if KEYBOARD_NAME == device.name:
            return device
    return None

def catlock():
    # Customize the keys below if you want a different shortcut

    # Left-hand keys
    lock_l_key1 = "KEY_LEFTCTRL"
    lock_l_key2 = "KEY_LEFTALT"

    # Right-hand keys
    lock_r_key1 = "KEY_RIGHTCTRL"
    lock_r_key2 = "KEY_RIGHTALT"

    # Third key (neutral)
    lock_key3 = "KEY_K"

    # Key prefixes to remove from string
    prefix_left = "KEY_LEFT"
    #prefix_right = "KEY_RIGHT" # Unused by default; feel free uncomment and use. Make sure to change other settings accordingly.
    prefix_other = "KEY_"

    if os.geteuid() != 0:
        print("This script MUST be run with sudo to grab hardware input.")
        sys.exit(1)

    kbd = get_keyboard()
    if not kbd:
        print("Keyboard not found. Check 'ls /dev/input/by-id/'")
        return

    print(f"LOCKED: {kbd.name}")
    print(f"Mouse is free. Keyboard is trapped. Press {lock_l_key1.removeprefix(prefix_left)}+{lock_l_key2.removeprefix(prefix_left)}+{lock_key3.removeprefix(prefix_other)} to unlock.")
    
    # Grab the device - this intercepts keys before Wayland sees them
    kbd.grab()

    ctrl_pressed = False
    alt_pressed = False

    try:
        # The script is now the 'gatekeeper'
        for event in kbd.read_loop():
            if event.type == ecodes.EV_KEY:
                data = evdev.categorize(event)
                
                # Track modifiers manually since we are reading raw events
                if lock_l_key1 in data.keycode or lock_r_key1 in data.keycode:
                    ctrl_pressed = (data.keystate != 0)
                if lock_l_key2 in data.keycode or lock_r_key2 in data.keycode:
                    alt_pressed = (data.keystate != 0)
                
                # Check for the unlock key (K)
                if lock_key3 in data.keycode and data.keystate == 1: # 1 = Key Down
                    if ctrl_pressed and alt_pressed:
                        break # Exit the loop to trigger the finally: ungrab
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # This block runs even if the script crashes
        kbd.ungrab()
        print("\nUNLOCKED: Keyboard returned to System.")

if __name__ == "__main__":
    catlock()