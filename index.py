# This file defines any custom types or data structures used throughout the project, such as configurations for video processing or subtitle formatting.

from typing import Dict, Any

class VideoConfig:
    def __init__(self, width: int = 1080, height: int = 1920, bitrate: str = "5M"):
        self.width = width
        self.height = height
        self.bitrate = bitrate

class SubtitleConfig:
    def __init__(self, font_size: int = 24, font_color: str = "white", bg_color: str = "black", opacity: float = 0.7):
        self.font_size = font_size
        self.font_color = font_color
        self.bg_color = bg_color
        self.opacity = opacity

class ProcessingConfig:
    def __init__(self, max_duration: int = 60):
        self.max_duration = max_duration

# Define any other custom types or data structures as needed.