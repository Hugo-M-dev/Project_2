import argparse
import os
from video_utils import process_video
from audio_utils import extract_audio
from subtitle_utils import generate_subtitles

def main():
    # Set up command-line argument parsing
    parser = argparse.ArgumentParser(description="Transform a standard video into a TikTok-optimized video.")
    parser.add_argument('Test projet.mp4', required=True, help='Path to the input video file.')
    parser.add_argument('output_tiktok_video.mp4', required=True, help='Path to save the output TikTok video file.')
    
    args = parser.parse_args()

    # Check if input file exists
    if not os.path.isfile(args.input):
        print(f"Error: The input file '{args.input}' does not exist.")
        return

    # Process the video
    try:
        print("Extracting audio...")
        audio_path = extract_audio(args.input)

        print("Generating subtitles...")
        subtitles = generate_subtitles(audio_path)

        print("Processing video...")
        process_video(args.input, args.output, subtitles)

        print(f"Video transformation complete. Output saved to '{args.output}'.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()