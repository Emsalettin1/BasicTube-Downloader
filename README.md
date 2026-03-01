# BasicTube Downloader

BasicTube Downloader is a simple PyQt6 application that allows users to download videos or audio from supported sites using `yt_dlp`. It provides options for high quality, low quality, or audio-only downloads and displays progress while downloading.

## Features

- Enter a video URL and choose download quality.
- High quality (best video + audio), low quality (worst), or audio-only (MP3).
- Progress bar updates during download.
- Handles errors and displays messages on completion.

## Requirements

- Python 3.7 or newer
- PyQt6
- yt_dlp
- **ffmpeg** – a command-line FFmpeg binary must be available on
  `PATH` or bundled with the application. On Windows include
  `ffmpeg.exe` in the same folder (see `DownloadThread.get_ffmpeg_path`).
  Linux/macOS users can install via their package manager or build
  using the provided `ffmpeg_build_conf.txt`.

Install the Python dependencies with:

```bash
pip install PyQt6 yt-dlp
```

> When packaging the app (e.g. with PyInstaller), make sure to copy
> the `ffmpeg` executable into the bundle so the downloader can locate
> it.

## Usage

Run the application with:

```bash
python main.py
```

## License

This project is licensed under the GNU General Public License v3.0 (GPL-3.0).

> **Note:** This software is provided for educational purposes only. Use responsibly and respect copyright laws.

## Acknowledgements

- [yt_dlp](https://github.com/yt-dlp/yt-dlp) for download capabilities.
- PyQt6 for the GUI framework. 
