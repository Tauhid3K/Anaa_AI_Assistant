import speech_recognition as sr

class VoiceInput:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise on initialization
        with self.microphone as source:
            print("Adjusting for ambient noise... Please wait.")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

    def listen(self, timeout=None, phrase_time_limit=None):
        """Listens for a phrase and returns the transcribed text."""
        with self.microphone as source:
            try:
                print("Listening...")
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                print("Processing speech...")
                text = self.recognizer.recognize_google(audio)
                return text.lower()
            except sr.WaitTimeoutError:
                return None
            except sr.UnknownValueError:
                # Speech was unintelligible
                return None
            except sr.RequestError as e:
                print(f"Could not request results from service; {e}")
                return None
            except Exception as e:
                print(f"An error occurred: {e}")
                return None

if __name__ == "__main__":
    vi = VoiceInput()
    print("Speak something...")
    result = vi.listen()
    print(f"You said: {result}")
