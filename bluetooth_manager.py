import asyncio
import time
from bleak import BleakScanner
import os
from dotenv import load_dotenv

load_dotenv()

class BluetoothManager:
    def __init__(self, target_name="Moto G85 5G"):
        self.target_name = target_name or os.getenv("PHONE_BT_NAME", "Moto G85 5G")
        self.is_active = False
        
        # Stability / Debounce settings
        self.detection_threshold = 10  # Seconds of consistent detection to activate
        self.loss_threshold = 20       # Seconds of consistent absence to deactivate
        
        self.first_detected_time = None
        self.last_seen_time = time.time()
        
        print(f"[Bluetooth] Initialized for device: {self.target_name}")

    async def scan_for_device(self):
        """Scans for the device and returns True if found in this cycle."""
        try:
            devices = await BleakScanner.discover(timeout=5.0)
            for d in devices:
                # Check for name match (case-insensitive)
                if d.name and self.target_name.lower() in d.name.lower():
                    return True
            return False
        except Exception as e:
            print(f"[Bluetooth] Scan Error: {e}")
            return False

    async def update_presence_state(self):
        """
        Main logic loop to determine if Anaa should be active.
        Returns the current state (True for Active, False for Sleep).
        """
        found = await self.scan_for_device()
        current_time = time.time()

        if found:
            self.last_seen_time = current_time
            if not self.is_active:
                # Logic for Activation
                if self.first_detected_time is None:
                    self.first_detected_time = current_time
                    print(f"[Bluetooth] Found {self.target_name}. Confirming stability...")
                
                elif current_time - self.first_detected_time >= self.detection_threshold:
                    self.is_active = True
                    self.first_detected_time = None # Reset
                    print(f"\n[Bluetooth] {self.target_name} detected for 10s -> Anaa ACTIVATED\n")
        else:
            # Logic for Deactivation
            self.first_detected_time = None # Reset activation timer if signal lost
            
            if self.is_active:
                if current_time - self.last_seen_time >= self.loss_threshold:
                    self.is_active = False
                    print(f"\n[Bluetooth] Phone lost for {self.loss_threshold}s -> Anaa SLEEPING\n")

        return self.is_active

    def check_presence_sync(self):
        """Synchronous wrapper to be called from main loop."""
        return asyncio.run(self.update_presence_state())

if __name__ == "__main__":
    # Test script for the module
    bt = BluetoothManager(target_name="Moto G85 5G")
    print("Starting test loop... Press Ctrl+C to stop.")
    try:
        while True:
            state = bt.check_presence_sync()
            status = "ACTIVE" if state else "IDLE/SLEEP"
            print(f"Current State: {status}", end="\r")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nTest stopped.")
