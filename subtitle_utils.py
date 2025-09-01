import os
import subprocess
import json
from vosk import Model, KaldiRecognizer

def transcribe_audio_to_subtitles(audio_path, model_path):
    """Transcribes audio to subtitles using Vosk."""
    if not os.path.exists(model_path):
        raise RuntimeError("Vosk model not found at specified path.")

    model = Model(model_path)
    recognizer = KaldiRecognizer(model, 16000)

    subtitles = []
    with open(audio_path, "rb") as audio_file:
        while True:
            data = audio_file.read(4000)
            if not data:
                break
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                if 'text' in result and result['text']:
                    subtitles.append(result['text'])

    # Finalize the transcription
    final_result = json.loads(recognizer.FinalResult())
    if 'text' in final_result and final_result['text']:
        subtitles.append(final_result['text'])

    return subtitles

def generate_timestamps(subtitles, duration):
    """Generates timestamps for the subtitles based on the duration."""
    timestamps = []
    segment_duration = duration / len(subtitles) if subtitles else 0

    for i, text in enumerate(subtitles):
        start_time = i * segment_duration
        end_time = start_time + segment_duration
        timestamps.append({"text": text, "start": start_time, "end": end_time})

    return timestamps

def format_subtitles_for_overlay(timestamps):
    """Formats the subtitles for overlay on the video."""
    formatted_subtitles = []
    for segment in timestamps:
        formatted_subtitles.append(f"{segment['start']:.2f} --> {segment['end']:.2f}\n{segment['text']}\n")
    return formatted_subtitles

def save_subtitles_to_file(subtitles, output_path):
    """Saves the formatted subtitles to a file."""
    with open(output_path, "w") as f:
        for subtitle in subtitles:
            f.write(subtitle)

def generate_subtitles(audio_path, model_path="model", output_path="subtitles.srt", duration=60):
    """Generates subtitles from audio and saves them to a file."""
    print("Transcribing audio to text...")
    raw_subtitles = transcribe_audio_to_subtitles(audio_path, model_path)
    
    print("Generating timestamps...")
    timestamps = generate_timestamps(raw_subtitles, duration)
    
    print("Formatting subtitles for overlay...")
    formatted_subtitles = format_subtitles_for_overlay(timestamps)
    
    print(f"Saving subtitles to {output_path}...")
    save_subtitles_to_file(formatted_subtitles, output_path)
    
    return output_path