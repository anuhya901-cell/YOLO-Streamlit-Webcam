import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
from ultralytics import YOLO
import av

# Load YOLO model once
model = YOLO("yolov8n.pt")

st.title("YOLOv8 Live Webcam Object Detection")

class YOLOProcessor(VideoProcessorBase):
    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")

        results = model(img)

        annotated = results[0].plot()

        return av.VideoFrame.from_ndarray(
            annotated,
            format="bgr24"
        )

webrtc_streamer(
    key="yolo",
    video_processor_factory=YOLOProcessor,
    media_stream_constraints={
        "video": True,
        "audio": False
    }
)