import os
from pydub import AudioSegment
from moviepy.editor import VideoFileClip

def extract_audio(video_path, audio_path):
    """Extracts audio from the given video file and saves it as a separate audio file."""
    try:
        video = VideoFileClip(video_path)
        audio = video.audio
        audio.write_audiofile(audio_path, codec='aac')
        audio.close()
        video.close()
    except Exception as e:
        raise RuntimeError(f"Error extracting audio: {e}")

def process_audio(audio_path):
    """Processes the audio file if necessary (e.g., normalization, filtering)."""
    try:
        audio = AudioSegment.from_file(audio_path)
        # Example: Normalize audio (optional)
        normalized_audio = audio.apply_gain(-audio.dBFS)
        normalized_audio.export(audio_path, format="wav")
    except Exception as e:
        raise RuntimeError(f"Error processing audio: {e}")