class EmotionDetector:
    def __init__(self):
        # Heuristic keywords for simple local detection
        # For advanced use, we'd use a transformer model or ask GPT to classify
        self.emotion_map = {
            "tired": ["tired", "sleepy", "exhausted", "low energy", "long day"],
            "happy": ["happy", "great", "awesome", "good", "excited", "yes", "glad"],
            "sad": ["sad", "down", "unhappy", "depressed", "lonely", "bad day"],
            "stressed": ["stressed", "busy", "pressure", "anxious", "worried", "deadline"],
            "neutral": [] # Default
        }

    def detect(self, text):
        """Detects emotion based on keyword analysis."""
        text = text.lower()
        for emotion, keywords in self.emotion_map.items():
            if any(word in text for word in keywords):
                return emotion
        return "neutral"

    def get_personality_adjustment(self, emotion):
        """Returns a brief instruction for the AI tone based on detected emotion."""
        adjustments = {
            "tired": "Speak in a calm, soothing, and supportive tone. Be brief and gentle.",
            "happy": "Be energetic, cheerful, and share the user's excitement.",
            "sad": "Be deeply supportive, empathetic, and encouraging. Offer comfort.",
            "stressed": "Be efficient, helpful, and calm. Try to reduce the user's pressure.",
            "neutral": "Maintain your standard helpful and intelligent persona."
        }
        return adjustments.get(emotion, adjustments["neutral"])

if __name__ == "__main__":
    detector = EmotionDetector()
    print(f"Emotion for 'I had such a long day, I am so tired': {detector.detect('I had such a long day, I am so tired')}")
