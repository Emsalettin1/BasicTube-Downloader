from PyQt6.QtCore import QThread, pyqtSignal
import yt_dlp
from pathlib import Path
import os
import sys

class DownloadThread(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal()
    error = pyqtSignal(str)

    def __init__(self, url, video_quality):
        super().__init__()
        self.url = url
        self.video_quality = video_quality

    def get_ffmpeg_path(self):
        if hasattr(sys, "_MEIPASS"):
            return os.path.join(sys._MEIPASS, "ffmpeg.exe")
        return "ffmpeg.exe"

    def run(self):
        try:
            downloads_folder = str(Path.home() / "Downloads")
            
            ydl_opts = {
                'format': self.video_quality,
                'merge_output_format': 'mp4',
                'ffmpeg_location': self.get_ffmpeg_path(),
                'outtmpl': os.path.join(downloads_folder, '%(title)s.%(ext)s'),
                'quiet': False,
                'noplaylist': True,
                'progress_hooks': [self.progress_hook],
            }

            if self.video_quality == "bestaudio/best":
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(self.url, download=True)
                filename = ydl.prepare_filename(info)
                
                if self.video_quality == "bestaudio/best":
                    base_name = os.path.splitext(filename)[0]
                    for ext in ['.webm', '.m4a', '.wav']:
                        webm_file = base_name + ext
                        if os.path.exists(webm_file):
                            os.remove(webm_file)

            self.finished.emit()
        except Exception as e:
            self.error.emit(f"Download error: {e}")

    def progress_hook(self, d):
        if d['status'] == 'downloading':
            percent_str = d['_percent_str'].replace('\x1b[0;94m', '').replace('\x1b[0m', '').replace('%', '').strip()
            try:
                percent = int(float(percent_str))
                self.progress.emit(percent)

            except ValueError:
                print(f"Could not parse percent: {percent_str}")