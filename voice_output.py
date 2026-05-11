import pyttsx3
import time
import random

class VoiceOutput:
    def __init__(self):
        self.engine = pyttsx3.init()
        # Set properties (optional)
        self.engine.setProperty('rate', 190)    # Slightly faster for a 'snappy' feel
        self.engine.setProperty('volume', 0.9)  # Volume 0-1
        
        # Get available voices
        voices = self.engine.getProperty('voices')
        # Prefer a female voice for Anaa if available (Zira on Windows)
        for voice in voices:
            if "Zira" in voice.name or "Female" in voice.name:
                self.engine.setProperty('voice', voice.id)
                break

    def speak(self, text):
        """Speaks the provided text with a minimal natural pause."""
        print(f"Anaa: {text}")
        # Minimal delay for a snappier response
        time.sleep(random.uniform(0.1, 0.3))
        self.engine.say(text)
        self.engine.runAndWait()

if __name__ == "__main__":
    vo = VoiceOutput()
    vo.speak("Hello Tauhid, I am Anaa. How can I help you today?")
