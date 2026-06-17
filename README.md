# YOLOv8 Streamlit Webcam Object Detection

## Project Overview

This project is a real-time webcam object detection web application built using YOLOv8, Streamlit, OpenCV, and WebRTC. The application captures live video from the webcam through a browser and detects objects in real time using a pretrained YOLOv8 model.

## Features

* Real-time webcam object detection
* Browser-based interface using Streamlit
* Object labels and bounding boxes
* Fast YOLOv8 inference
* Easy-to-use web application

## Technologies Used

* Python
* YOLOv8 (Ultralytics)
* Streamlit
* OpenCV
* Streamlit-WebRTC
* PyTorch

## Project Structure

YOLO_Streamlit_Webcam/

├── app.py

├── README.md

├── requirements.txt

└── venv/

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install ultralytics streamlit opencv-python streamlit-webrtc av
```

## Running the Application

```bash
streamlit run app.py
```

After running the command, open:

```text
http://localhost:8501
```

in your browser.

## How It Works

1. The user opens the Streamlit web application.
2. Webcam access is requested through the browser.
3. YOLOv8 processes each video frame.
4. Detected objects are displayed with labels and bounding boxes.
5. Results are shown in real time.

## Applications

* Smart Surveillance Systems
* AI CCTV Monitoring
* Security Systems
* Object Tracking
* Computer Vision Research

## Future Enhancements

* Person Counting
* Vehicle Detection and Counting
* Face Mask Detection
* Custom Object Detection Models
* Cloud Deployment

## Author

Naru Anuhya

## License

This project is created for educational and learning purposes.
