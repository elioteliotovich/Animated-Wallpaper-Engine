import os
import sys
import win32gui
from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtMultimediaWidgets import QVideoWidget

class WallpaperWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Убираем рамки и делаем окно полупрозрачным для корректного рендеринга
        self.setWindowFlags(self.windowFlags() | int(self.windowFlags().Window) | 0x00000800 | 0x00000080)
        
        # Принудительно растягиваем окно под размер экрана
        screen = QApplication.primaryScreen().geometry()
        self.setGeometry(0, 0, screen.width(), screen.height())
        
        self.media_player = QMediaPlayer()
        self.video_widget = QVideoWidget()
        
        # РАСТЯГИВАЕМ ВИДЕО НА ВЕСЬ ЭКРАН (ИГНОРИРУЯ ПРОПОРЦИИ РОЛИКА)
        self.video_widget.setAspectRatioMode(Qt.AspectRatioMode.IgnoreAspectRatio)
        
        self.setCentralWidget(self.video_widget)
        self.media_player.setVideoOutput(self.video_widget)
        
        self.audio_output = QAudioOutput()
        self.audio_output.setMuted(True)
        self.media_player.setAudioOutput(self.audio_output)
        
        self.media_player.setLoops(QMediaPlayer.Loops.Infinite)
        
        current_dir = os.path.dirname(os.path.abspath(__file__))
        video_path = os.path.join(current_dir, "Video", "wallpaper.mp4")
        
        if os.path.exists(video_path):
            self.media_player.setSource(QUrl.fromLocalFile(video_path))
            self.media_player.play()

    def attach_to_desktop(self):
        progman = win32gui.FindWindow("Progman", None)
        win32gui.SendMessageTimeout(progman, 0x052C, 0, 0, 0, 1000)
        workerw = None
        def enum_windows_proc(hwnd, extra):
            nonlocal workerw
            shell = win32gui.FindWindowEx(hwnd, 0, "SHELLDLL_DefView", None)
            if shell:
                workerw = win32gui.FindWindowEx(0, hwnd, "WorkerW", None)
            return True
        win32gui.EnumWindows(enum_windows_proc, None)
        my_hwnd = int(self.winId())
        win32gui.SetParent(my_hwnd, workerw)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WallpaperWindow()
    window.show()
    window.attach_to_desktop()
    sys.exit(app.exec())
