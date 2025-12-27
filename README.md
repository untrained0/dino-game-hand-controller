# 🦖 Dino Game Hand Gesture Controller

Control the Chrome Dino Game using hand gestures! This project uses **MediaPipe** for real-time hand tracking and **OpenCV** for computer vision to detect your index finger position and trigger jumps in the game.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-green)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Real-time Hand Tracking** - Uses MediaPipe's hand landmark detection
- **Gesture-Based Control** - Jump by raising your index finger above the target zone
- **Visual Feedback** - See hand landmarks and jump zone on screen
- **Low Latency** - Optimized for responsive gameplay
- **Easy Setup** - Simple installation and configuration

## 🎮 How It Works

1. The webcam captures your hand movements in real-time
2. MediaPipe detects 21 hand landmarks including your index finger tip
3. When your index finger enters the "jump zone" (above the green rectangle), it triggers a spacebar press
4. The Chrome Dino jumps over obstacles!

## 📋 Prerequisites

- Python 3.8 or higher
- Webcam
- Windows/macOS/Linux

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/untrained0/dino-game-hand-controller.git
cd dino-game-hand-controller
```

### 2. Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the Hand Landmarker Model

Download the MediaPipe hand landmarker model:

**Windows (PowerShell):**
```powershell
Invoke-WebRequest -Uri "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task" -OutFile "hand_landmarker.task"
```

**macOS/Linux:**
```bash
curl -o hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
```

## 🎯 Usage

### Step 1: Open Chrome Dino Game

- Go to `chrome://dino` in Google Chrome, OR
- Disconnect from the internet and try to visit any website

### Step 2: Run the Controller

```bash
python main.py
```

### Step 3: Play!

1. Position your hand in front of the webcam
2. You'll see your hand landmarks displayed on screen
3. Move your **index finger above the green rectangle** to make the dino jump
4. The rectangle turns **red** when a jump is triggered
5. Press `q` to quit the application

## 🎛️ Configuration

You can customize the following in `main.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| Camera Width | 1280 | Webcam capture width |
| Camera Height | 720 | Webcam capture height |
| Jump Zone X | 600-680 | Horizontal range for jump detection |
| Jump Zone Y | < 260 | Vertical threshold for jump detection |
| `num_hands` | 2 | Maximum number of hands to detect |

## 🛠️ Project Structure

```
dino-game-hand-controller/
├── main.py                 # Main application script
├── hand_landmarker.task    # MediaPipe hand detection model
├── requirements.txt        # Python dependencies
└── README.md              # Documentation
```

## 🔧 Troubleshooting

### Camera not working
- Ensure your webcam is connected and not being used by another application
- Try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` if you have multiple cameras

### Hand not detected
- Ensure good lighting conditions
- Keep your hand within the camera frame
- Avoid cluttered backgrounds

### Dino not jumping
- Make sure the Chrome Dino game window is **focused/active**
- The spacebar press is sent to the currently active window
- Try clicking on the game before raising your finger

### MediaPipe import error
- Ensure you have MediaPipe version 0.10.9 or later installed
- Run `pip install --upgrade mediapipe`

## 📚 Technologies Used

- **[MediaPipe](https://developers.google.com/mediapipe)** - Google's ML framework for hand tracking
- **[OpenCV](https://opencv.org/)** - Computer vision library for image processing
- **[PyAutoGUI](https://pyautogui.readthedocs.io/)** - Cross-platform GUI automation

## 🙏 Acknowledgments

- Google MediaPipe team for the hand tracking solution
- The Chrome Dino game developers at Google


⭐ **Star this repo if you found it helpful!** ⭐

## 🔑 Keywords

`hand-gesture-recognition` `mediapipe` `opencv` `python` `computer-vision` `hand-tracking` `gesture-control` `dino-game` `chrome-dino` `automation` `pyautogui` `webcam` `real-time` `machine-learning` `ai`
