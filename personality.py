import datetime

class PersonalityEngine:
    def __init__(self):
        self.modes = {
            "friendly": "Friendly and conversational.",
            "motivational": "High-energy and encouraging.",
            "calm_support": "Soothing and empathetic.",
            "focus": "Productive, concise, and task-oriented.",
            "playful": "Witty and lighthearted."
        }
        self.current_mode = "friendly"

    def determine_mode(self, emotion, user_text, history_context=None):
        """Determines the best personality mode based on context."""
        hour = datetime.datetime.now().hour
        
        # 1. Time-based overrides
        if 8 <= hour <= 17: # Work hours
            self.current_mode = "focus"
        elif 22 <= hour or hour <= 6: # Night time
            self.current_mode = "calm_support"
        
        # 2. Emotion-based overrides
        if emotion == "happy":
            self.current_mode = "playful"
        elif emotion == "sad":
            self.current_mode = "calm_support"
        elif emotion == "stressed":
            self.current_mode = "focus"
        
        # 3. Intent-based (Simple keyword check)
        text = user_text.lower()
        if any(word in text for word in ["help", "task", "work", "organize", "schedule"]):
            self.current_mode = "focus"
        elif any(word in text for word in ["joke", "fun", "bored"]):
            self.current_mode = "playful"
        elif any(word in text for word in ["depressed", "hard", "tired"]):
            self.current_mode = "calm_support"

        return self.current_mode

    def get_system_prompt_addition(self):
        """Returns the personality part of the system prompt."""
        description = self.modes.get(self.current_mode, self.modes["friendly"])
        return f"Current Personality Mode: {self.current_mode.upper()} - {description}"

if __name__ == "__main__":
    pe = PersonalityEngine()
    print(f"Mode for 'sad' emotion: {pe.determine_mode('sad', 'I feel bad')}")
    print(pe.get_system_prompt_addition())
