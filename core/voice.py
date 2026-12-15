# core/voice.py
import os
import random
import time
import speech_recognition as sr
import pygame
from gtts import gTTS
from PySide6.QtCore import QThread, Signal, Slot
from datetime import datetime


class JarvisVoiceThread(QThread):
    """JARVIS background voice engine communicating with TITAN through Qt Signals."""
    command_heard = Signal(str)  # Emits the exact processed string command
    status_changed = Signal(str)  # Emits current status ("Listening...", "Speaking...", etc.)
    wake_word_detected = Signal()  # Signal fired when 'jarvis' is heard

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.is_running = True
        self.recognizer = sr.Recognizer()

        # Responses from your original setup
        self.wake_responses = [
            "Yes Boss.",
            "At your service.",
            "Yo, what's up?",
            "Ready when you are!"
        ]

    def speak(self, text: str, lang: str = "en", tld: str = "ca") -> None:
        """Plays TTS using your pygame routine in a safe background context."""
        self.status_changed.emit("Speaking...")
        try:
            tts = gTTS(text=text, lang=lang, tld=tld)
            temp_file = 'temp_jarvis.mp3'
            tts.save(temp_file)

            pygame.mixer.init()
            pygame.mixer.music.load(temp_file)
            pygame.mixer.music.play()

            # Wait smoothly for audio to complete without blocking GUI loops
            while pygame.mixer.music.get_busy() and self.is_running:
                self.msleep(100)

            pygame.mixer.music.unload()
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except Exception as e:
            print(f"[JARVIS TTS ERROR] {e}")

        self.status_changed.emit("Idle")

    def run(self) -> None:
        self.status_changed.emit("Initializing JARVIS core...")
        self.speak("Initializing Jarvis core system module.")

        while self.is_running:
            self.status_changed.emit("Listening for Wake Word...")

            try:
                with sr.Microphone() as source:
                    # Capture brief background audio to check for wake-word
                    audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=2)

                word = self.recognizer.recognize_google(audio).lower()

                if "jarvis" in word:
                    self.wake_word_detected.emit()
                    self.speak(random.choice(self.wake_responses))

                    self.status_changed.emit("Awaiting instruction...")
                    with sr.Microphone() as source:
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)

                    command = self.recognizer.recognize_google(audio)
                    self.command_heard.emit(command)

            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                # Catch-all for noise, parsing issues, etc.
                pass

            self.msleep(100)  # Prevents thread from hammering the CPU

    def stop(self) -> None:
        self.is_running = False
        try:
            pygame.mixer.quit()
        except:
            pass
        self.wait()