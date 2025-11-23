import time
from pygame import mixer
import pyttsx3

class AlertManager:
    def __init__(self, cooldown=5, use_voice=False):
        self.last_alert_time = 0
        self.cooldown = cooldown  # seconds
        self.use_voice = use_voice
        self.engine = pyttsx3.init()
        mixer.init()
        mixer.music.load("assets/music.wav")

    def _can_alert(self):
        return time.time() - self.last_alert_time >= self.cooldown

    def play_alert(self, message="Alert!"):
        if self._can_alert():
            try:
                mixer.music.play()
                if self.use_voice:
                    self.engine.say(message)
                    self.engine.runAndWait()
                self.last_alert_time = time.time()
            except Exception as e:
                print(f"[Alert Error] {e}")
