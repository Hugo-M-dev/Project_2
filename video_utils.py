import cv2
import numpy as np
from moviepy.editor import VideoFileClip, CompositeVideoClip, TextClip

def load_video(input_path):
    """Load a video file using MoviePy."""
    return VideoFileClip(input_path)

def crop_to_vertical(clip):
    """Crop the video to a 9:16 aspect ratio centered on the middle of the frame."""
    width, height = clip.size
    new_width = height * 9 / 16
    x_center = width / 2
    x1 = int(x_center - new_width / 2)
    x2 = int(x_center + new_width / 2)
    return clip.crop(x1=x1, y1=0, x2=x2, y2=height)

def apply_fade_effects(clip):
    """Apply fade-in and fade-out effects to the video clip."""
    return clip.fadein(1).fadeout(1)

def apply_color_filter(clip, brightness=1.2, contrast=1.2):
    """Apply brightness and contrast adjustments to the video clip."""
    def color_filter(get_frame, t):
        frame = get_frame(t)
        frame = cv2.convertScaleAbs(frame, alpha=contrast, beta=brightness)
        return frame
    return clip.fl(color_filter)

def add_subtitles(clip, subtitles):
    """Overlay subtitles on the video clip."""
    subtitle_clips = []
    for text, start, duration in subtitles:
        txt_clip = TextClip(text, fontsize=24, color='white', bg_color='black', size=clip.size)
        txt_clip = txt_clip.set_position('bottom').set_start(start).set_duration(duration)
        subtitle_clips.append(txt_clip)
    return CompositeVideoClip([clip] + subtitle_clips)

def export_video(clip, output_path):
    """Export the final video to the specified output path."""
    clip.write_videofile(output_path, codec='libx264', bitrate='5000k')

def process_video(input_path, output_path, subtitles):
    """Main function to process the video."""
    print("Loading video...")
    clip = load_video(input_path)
    
    print("Cropping to vertical format...")
    clip = crop_to_vertical(clip)
    
    print("Applying fade effects...")
    clip = apply_fade_effects(clip)
    
    print("Applying color filter...")
    clip = apply_color_filter(clip)
    
    print("Adding subtitles...")
    clip = add_subtitles(clip, subtitles)
    
    print("Exporting video...")
    export_video(clip, output_path)
    
    print("Processing complete.")