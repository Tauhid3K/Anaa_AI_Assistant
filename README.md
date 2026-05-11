# Anaa: Advanced AI Voice System

Anaa is a high-fidelity AI assistant featuring long-term vector memory, emotion awareness, and real-time personality adaptation.

## 📁 Modular Structure
- `main.py`: Central controller for Presence -> Wake -> Active loop.
- `bluetooth_manager.py`: Detects phone proximity via Bluetooth.
- `memory_vector.py`: Long-term storage using ChromaDB (Local Vector DB).
- `emotion.py`: Real-time keyword-based emotion detection.
- `personality.py`: Dynamic state machine for AI persona adjustment.
- `ai_engine.py`: OpenAI GPT integration with enriched context injection.
- `wake_word.py`: Fast "AnAa" detection engine.
- `voice_input.py` / `voice_output.py`: High-quality STT and TTS.

## ⚙️ Installation (Windows)

1. **Install Dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
2. **Setup .env:**
   - Copy `.env.example` to `.env`.
   - Add your `OPENAI_API_KEY`.
   - Set `PHONE_BT_NAME` to your phone's Bluetooth name (ensure phone is discoverable).

## 🚀 How to Run
```powershell
python main.py
```

## 🎤 Key Features
1. **Bluetooth Presence:** Anaa only wakes up if your phone is nearby.
2. **Vector Memory:** Anaa remembers things you told her weeks ago by searching a local database.
3. **Emotion Aware:** If you say "I'm stressed," Anaa's tone will shift to "Focus/Calm" mode.
4. **Adaptive Personality:** Changes behavior based on time of day and user mood.

## 🛠️ Troubleshooting
- **Bluetooth Detection:** Ensure your phone's Bluetooth is ON and "Discoverable". If `bleak` fails to find it, check Windows Bluetooth settings.
- **Microphone:** If STT is slow, check your internet connection (Google STT requires it).
- **Vector DB:** ChromaDB stores data in `./memory_db`. You can delete this folder to reset Anaa's memory.
