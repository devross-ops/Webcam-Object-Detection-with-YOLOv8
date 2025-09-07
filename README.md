# Basic Webcam Object Detection with YOLOv8

A simple Python application that performs real-time object detection using a webcam, powered by Ultralytics' YOLOv8 model. Displays both the standard webcam feed and the annotated detection feed side-by-side for comparison.

## Features

- Real-time object detection using the YOLOv8 model.
- Dual-window display: raw webcam feed vs. AI-annotated feed.
- Press 'c' on your keyboard to stop the application gracefully.

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/devross-ops/Webcam-Object-Detection-with-YOLOv8.git
    cd Webcam-Object-Detection-with-YOLOv8.git
    ```

2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Ensure you have a webcam connected.
2.  Run the script:
    ```bash
    python object_detection.py
    ```
3.  To exit, press the 'c' key.

## Model

This project uses the `yolov8s.pt` (small) model by default for a balance of speed and accuracy. You can change the model in the code to any YOLOv8 model (n, s, m, l, x).

| Model | Size | Speed | Accuracy |
| :--- | :--- | :--- | :--- |
| `yolov8n.pt` | Nano | ⚡ Fastest | ⬇️ Lowest |
| `yolov8s.pt` | Small | 🏃 Fast | ✅ Medium |
| `yolov8m.pt` | Medium | 🚶 Moderate | 👍 Good |
| `yolov8l.pt` | Large | 🐢 Slow | 🔥 High |
| `yolov8x.pt` | X-Large | 🐌 Slowest | 🚀 Highest |

**Note:** Larger models will require more processing power and may run slower on standard laptops.

## Code Overview

The core functionality is built using:
- **[OpenCV](https://opencv.org/)**: For video capture and image display.
- **[Ultralytics YOLO](https://ultralytics.com/)**: For loading the model and performing object detection.