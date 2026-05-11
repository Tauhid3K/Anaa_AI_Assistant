import time
import random
import sys
import os
from dotenv import load_dotenv
from wake_word import WakeWordDetector
from voice_input import VoiceInput
from voice_output import VoiceOutput
from ai_engine import AIEngine
from memory_vector import VectorMemory
from emotion import EmotionDetector
from personality import PersonalityEngine
from bluetooth_manager import BluetoothManager

# Load environment variables
load_dotenv()

def main():
    print("--- ANAA: ADVANCED AI SYSTEM STARTING ---")
    
    # Initialize all modules
    try:
        detector = WakeWordDetector(wake_word="anaa")
        voice_in = VoiceInput()
        voice_out = VoiceOutput()
        ai = AIEngine()
        memory = VectorMemory()
        emotion_engine = EmotionDetector()
        personality_engine = PersonalityEngine()
        bt_manager = BluetoothManager()
    except Exception as e:
        print(f"CRITICAL ERROR DURING INITIALIZATION: {e}")
        return

    # 0. CONFIGURATION
    use_bluetooth = os.getenv("USE_BLUETOOTH", "True").lower() == "true"
    use_wake_word = os.getenv("USE_WAKE_WORD", "True").lower() == "true"
    
    if use_bluetooth:
        print(f"System fully operational. Monitoring Bluetooth presence for '{os.getenv('PHONE_BT_NAME', 'Moto G85 5G')}'...")
    else:
        print("System fully operational. Bluetooth check BYPASSED.")

    while True:
        # 1. BLUETOOTH STATE UPDATE
        if use_bluetooth:
            is_phone_present = bt_manager.check_presence_sync()
            if not is_phone_present:
                time.sleep(2) 
                continue
        
        # 2. WAKE WORD DETECTION
        if use_wake_word:
            print("[Status] Anaa is active and listening for wake word...")
            if not detector.wait_for_wake_word():
                continue
            voice_out.speak("Yes, I'm here.")

        # 3. ACTIVE CONVERSATION LOOP
        print("[Status] Conversation active. Speak freely...")
        last_activity = time.time()
        is_active = True
        
        while is_active:
                user_text = voice_in.listen(timeout=5, phrase_time_limit=10)
                
                if user_text:
                    print(f"Tauhid: {user_text}")
                    last_activity = time.time()
                    
                    # Exit condition
                    if "sleep" in user_text:
                        voice_out.speak("Understood. I'll be here if you need me.")
                        is_active = False
                        break
                    
                    # EMOTION DETECTION
                    current_emotion = emotion_engine.detect(user_text)
                    print(f"[DEBUG] Emotion: {current_emotion}")
                    
                    # PERSONALITY ADAPTATION
                    current_personality = personality_engine.determine_mode(current_emotion, user_text)
                    print(f"[DEBUG] Personality Mode: {current_personality}")
                    
                    # MEMORY RETRIEVAL (Vector DB)
                    relevant_memories = memory.retrieve_memories(user_text, n_results=2)
                    mem_context = "; ".join(relevant_memories) if relevant_memories else "None"
                    print(f"[DEBUG] Retrieved Memories: {mem_context}")
                    
                    # GET AI RESPONSE
                    response = ai.get_response(
                        user_input=user_text,
                        memory_context=mem_context,
                        emotion_state=current_emotion,
                        personality_state=current_personality
                    )
                    
                    # SPEAK RESPONSE
                    voice_out.speak(response)
                    
                    # STORE NEW MEMORY
                    memory.store_memory(f"Tauhid said: {user_text}. Anaa responded: {response}")
                
                # INACTIVITY TIMEOUT (60s)
                if time.time() - last_activity > 60:
                    voice_out.speak("Returning to standby mode to save power.")
                    is_active = False
        
        # Small delay between wake-word check cycles
        time.sleep(0.1)

if __name__ == "__main__":
    main()
