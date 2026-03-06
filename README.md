# Perfect Circle Maker

A small Python script that uses `pyautogui` to draw a circle by moving the mouse cursor automatically.

## Demo

### Preview Image

![Perfect Circle Preview](Demo/PerfectCircleImg.JPG)

### Animated Demo

![Perfect Circle Drawing Demo](Demo/DemoGif.gif)

## Requirements

- Python 3.8+
- `pyautogui`

Install dependency:

```bash
pip install pyautogui
```

## Project Structure

- `PerfectCircle.py` - Main script that draws the circle.
- `Demo/` - Optional demo assets.

## How It Works

1. Run the script.
2. Move your mouse to the center point where you want the circle.
3. Wait 2 seconds for the script to begin.
4. The script presses and holds left mouse button, traces a circular path, then releases.

## Run

From the project folder:

```bash
python PerfectCircle.py
```

## Notes

- Default radius is set in code: `radius = 200`.
- Keep your target drawing app open and focused before the countdown ends.
- To stop quickly, move the mouse to a screen corner (PyAutoGUI fail-safe).
