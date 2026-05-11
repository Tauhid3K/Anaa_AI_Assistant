import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AIEngine:
    def __init__(self):
        # Configuration from environment variables
        self.api_key = os.getenv("LLM_API_KEY", "ollama") # Default to 'ollama' for local
        self.base_url = os.getenv("LLM_BASE_URL", "http://localhost:11434/v1") # Default Ollama URL
        self.model = os.getenv("LLM_MODEL", "llama3") # Default local model
        
        # Initialize OpenAI client (can point to local server)
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
        
        # Base System Prompt
        self.base_system_prompt = (
            "You are Anaa, a highly intelligent, emotionally aware personal AI assistant for Tauhid. "
            "You are witty, helpful, and deeply connected to Tauhid's needs. "
            "You have access to short-term memory, long-term vector memory, emotion state, and personality state. "
            "Never refer to yourself as Jarvis. You are Anaa."
        )
        
        self.history = []
        self.max_history = 15

    def get_response(self, user_input, memory_context="", emotion_state="", personality_state=""):
        """Sends user input to the LLM with enriched context."""
        
        # Build the dynamic system prompt
        enriched_system_prompt = (
            f"{self.base_system_prompt}\n\n"
            f"--- CURRENT CONTEXT ---\n"
            f"Relevant Long-term Memories: {memory_context}\n"
            f"User Current Emotion: {emotion_state}\n"
            f"Your Current Personality Mode: {personality_state}\n"
            f"--- INSTRUCTIONS ---\n"
            f"Adjust your tone and vocabulary based on the emotion and personality state above."
        )

        # Prepare messages
        messages = [{"role": "system", "content": enriched_system_prompt}]
        
        # Add short-term history
        messages.extend(self.history)
        
        # Add current user input
        messages.append({"role": "user", "content": user_input})

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages
            )
            ai_message = response.choices[0].message.content
            
            # Update history
            self.history.append({"role": "user", "content": user_input})
            self.history.append({"role": "assistant", "content": ai_message})
            
            # Trim history
            if len(self.history) > self.max_history * 2:
                self.history = self.history[-(self.max_history * 2):]
                
            return ai_message
        except Exception as e:
            if "Connection error" in str(e) or "11434" in str(e):
                return "I can't reach my local brain. Is Ollama running?"
            return f"Anaa is having a slight neural glitch. Error: {str(e)}"

if __name__ == "__main__":
    # Test
    ai = AIEngine()
    print(ai.get_response("Hello Anaa", "Tauhid is a developer", "Happy", "Playful"))
