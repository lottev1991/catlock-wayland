# Catlock for Wayland
Keyboard lock script for the Wayland protocol on Linux.

## What this script does
It locks your keyboard with a keyboard shortcut. This is convenient for when you have a pet (e.g. a cat) who sometimes walks over your keyboard, a young child who sometimes touches your keyboard, an annoying person in your house who likes to prank you by typing things on your computer when you're AFK, etc.

There's already a built-in way to lock your computer entirely, but sometimes you only want to lock your keyboard while keeping the screen and mouse working (e.g. you want to watch videos with your pet and/or young child).

## For X11 users
There's already a great script for X11, which you can find [here](https://github.com/rafalcieslak/catlock). Note that it also locks the mouse, which this Wayland script doesn't do (since I didn't consider it necessary).

## For Windows users
There's a great keyboard lock script for AutoHotkey 1, which you can find [here](https://github.com/sophice/ahk-keyboard-locker). This one works similarly to the Wayland script (aka, it only locks the keyboard). You need AutoHotkey 1 for this (not 2!), which you can download [here](https://www.autohotkey.com/) (click "Download v1.1 (deprecated)").

## How to make this script work
There are some prerequisites needed to make this script work on Wayland, some of them due to the inherent security layers:
1. Make sure you've installed the `evdev` Python library; this is the only requirement. (Of course, you also need Python 3.x, but you probably already have that on your system since it tends to ship with Linux by default.)
2. Download the files of this repository to a location on your hard drive.
3. Turn this script into a sudoer by copying the code underneath into a terminal (it forces bash regardless of shell, so it's shell-neutral). This step is *technically* optional, but **highly recommended** so you don't need to type in your password every time you activate it. This is because this script *needs* sudo in order to work. Change `/PATH/TO/catlock.py` to the full path to the Python script.
```
sudo bash -c 'cat << EOF > /etc/sudoers.d/catlock
USERNAME ALL=(ALL) NOPASSWD: /usr/bin/python3 /PATH/TO/catlock.py
EOF'
```
4. Pair the `catlock-wrapper.sh` bash script to a hotkey on your system. On KDE, you can do this in **System Settings > Keyboard > Shortcuts** (it might be different if you use GNOME or another desktop environment). I advise using the same shortcut that's used in the Python script (by default `CTRL+ALT+K`).

## Customization
Feel free to customize the Python script to your heart's content; in fact, some parts are *required* to be edited for the script to work.

### Variables
- By default, the `catlock-wrapper.sh` bash script uses `konsole` as its terminal. Of course, if you use GNOME you need to change this to `gnome-terminal`. Other desktop environments may use different terminals. **Make sure to adjust this if necessary, otherwise your script may not work!** (You can leave it as-is if you use KDE.)
- Change the `/path/to/catlock.py` in the aforementioned bash script to the absolute path to the Python script. **REQUIRED.**
    #### Python variables you can change
    - `KEYBOARD_NAME` - **REQUIRED TO EDIT** for the script to work! If you're unsure, run `libinput list-devices` in a terminal and see if your keyboard is listed. You need the *exact* name string (case-sensitive).
    ##### Keys
    Every key needs the `KEY_` prefix.
    - `lock_l_key1` (default: `"KEY_LEFTCTRL"`)
    - `lock_l_key2` (default: `"KEY_LEFTALT"`)
    - `lock_r_key1` (default: `"KEY_RIGHTCTRL"`)
    - `lock_r_key2` (default: `"KEY_RIGHTALT"`)
    - `lock_key3` (default: `"KEY_K"`)

You're of course free to change other things about this script (e.g. adding keys, removing keys, etc.).

## Acknowledgement
A large chunk of the code in this script has been written with the help of Google Gemini. I did edit some things manually (e.g. I made the keyboard shotcuts easier to customize, I changed how the keyboard name was parsed, as well as a few other small things). The script has been human-tested and should work without problems.