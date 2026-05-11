import speech_recognition as sr

class WakeWordDetector:
    def __init__(self, wake_word="anaa"):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.wake_word = wake_word.lower()
        
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def wait_for_wake_word(self):
        """Listens continuously until the wake word is detected."""
        print(f"Waiting for wake word '{self.wake_word}'...")
        # Common misinterpretations of "AnAa" or "Anaa"
        aliases = [self.wake_word, "anna", "ana", "on a", "un a", "honor", "owner"]
        
        while True:
            with self.microphone as source:
                try:
                    audio = self.recognizer.listen(source, timeout=None, phrase_time_limit=2)
                    text = self.recognizer.recognize_google(audio).lower()
                    print(f"Detected: {text}")
                    
                    if any(alias in text for alias in aliases):
                        return True
                except sr.UnknownValueError:
                    continue
                except sr.WaitTimeoutError:
                    continue
                except Exception as e:
                    print(f"Wake word detection error: {e}")
                    continue

if __name__ == "__main__":
    detector = WakeWordDetector()
    if detector.wait_for_wake_word():
        print("Wake word detected!")
