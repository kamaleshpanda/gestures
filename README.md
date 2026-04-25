# Gesture-Based Game Controller

What if interacting with a game felt as natural as moving your body?

This project explores a simple shift in perspective:  
instead of learning how to control machines, what if machines learned how to respond to us?

Using computer vision, this system turns natural human motion into real-time game input — no keyboard, no controller, just movement.

## The Idea

Most digital interactions are built around devices — keyboards, controllers, touchscreens.

This project flips that model.

It experiments with a more intuitive interaction layer, where:
- Movement becomes input  
- Gestures replace buttons  
- The body becomes the interface  

---

## How it works

The system captures live video from a webcam and interprets body motion in real time:

- Shoulder movement → Left / Right navigation  
- Right hand → Jump  
- Left hand → Duck / Crouch  

Under the hood:
- **MediaPipe** detects pose and hand landmarks  
- **OpenCV** processes the video stream  
- **PyAutoGUI** converts gestures into keyboard inputs  

---

## Where it was tested

This setup was tested on:
- Temple Run  
- Subway Surfers  

The interaction feels surprisingly natural — almost like the game is responding to your intent rather than predefined controls.

---
## Tech stack

- Python  
- OpenCV  
- MediaPipe  
- PyAutoGUI  
- NumPy  
---
Requirements
Python 3.10+

Install dependencies:
```bash
pip install -r requirements.txt
```
##  How to Run the Project

### 1. Clone the repository
```bash
git clone https://github.com/kamaleshpanda/gestures-game-controller.git
cd gestures-game-controller
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the project

For full gesture control:
```bash
python full_gesture_control.py
```

For only left-right control:
```bash
python left_right_control.py
```

Make sure your webcam is enabled.

---

## Which File Should You Use?

- `left_right_control.py`  
  Use this for **basic left/right movement only**.

- `full_gesture_control.py`  
  This is the **complete system**, including:
  - Left / Right movement  
  - Jump (right hand)  
  - Duck / Crouch (left hand)  

---

##  Project Structure

```
gesture-game-controller/
│
├── left_right_control.py
├── full_gesture_control.py
├── requirements.txt
├── LICENSE
└── .gitignore
```
---

## What This Represents

Gesture-based interaction isn’t new, but building it from scratch gave me a better understanding of how natural human movement can be translated into digital input.

This project explores a simple idea:  
what if interacting with systems felt more natural and intuitive?

It’s a small step toward more human-centered interaction.

---

## Future Improvements

- Custom gesture recognition  
- User calibration system  
- Visual UI overlay  
- Support for more games  

---

## Contribution

Feel free to fork the repo and experiment with improvements.

---

## Author

Kamalesh Panda
