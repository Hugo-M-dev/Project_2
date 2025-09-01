# TikTok Video Transformer

This project transforms standard videos into TikTok-optimized videos by cropping them to a vertical 9:16 format, adding visual effects, and generating automatic subtitles from the audio. The entire process is handled using free and open-source libraries, ensuring that no paid or proprietary APIs are used.

## Features

- **Video Cropping**: Automatically crops videos to a 9:16 aspect ratio, centering on the area of interest.
- **Visual Effects**: Applies fade transitions and color filters (brightness and contrast adjustments).
- **Subtitle Generation**: Transcribes audio to subtitles using local speech recognition models (e.g., Vosk).
- **Exporting**: Outputs the final video in MP4 format with H.264 codec, suitable for TikTok.

## Project Structure

```
tiktok_video_transformer
├── src
│   ├── main.py            # Entry point of the application
│   ├── video_utils.py     # Video processing functions
│   ├── audio_utils.py     # Audio extraction and processing functions
│   ├── subtitle_utils.py   # Subtitle generation functions
│   └── types
│       └── index.py       # Custom types and data structures
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## Installation

To install the required libraries, run the following command:

```
pip install -r requirements.txt
```

## Usage

To transform a video into a TikTok-optimized format, run the following command:

```
python src/main.py --input <input_video.mp4> --output <output_tiktok_video.mp4>
```

Replace `<input_video.mp4>` with the path to your input video file and `<output_tiktok_video.mp4>` with the desired output file name.

## Dependencies

This project requires the following libraries:

- MoviePy
- OpenCV
- SpeechRecognition
- Vosk
- pydub

## Notes

- Ensure that you have a compatible local speech recognition model installed for subtitle generation.
- The script is designed to handle edge cases, such as the absence of audio or electronic videos.
- The maximum duration for the output video is limited to 60 seconds to comply with TikTok's guidelines.

## License

This project is open-source and available for modification and distribution under the MIT License.