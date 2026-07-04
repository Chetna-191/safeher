import speech_recognition as sr
import requests
import json

TRIGGER_WORD = "help"  # Change this to any word you want
BACKEND_URL  = "http://localhost:5000/api/trigger-sos"

def listen_for_trigger():
    """Continuously listen to mic and detect trigger word"""
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print(f"🎤 SafeHer is listening for trigger word: '{TRIGGER_WORD}'")
    print("   Speak near your mic. Say 'help' to trigger SOS.")
    print("   Press Ctrl+C to stop.\n")

    with mic as source:
        # Adjust for background noise
        print("🔇 Adjusting for background noise... please wait")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("✅ Ready! Listening...\n")

        while True:
            try:
                print("👂 Listening...")
                # Listen for up to 5 seconds at a time
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

                # Convert speech to text
                text = recognizer.recognize_google(audio).lower()
                print(f"🗣️  Heard: '{text}'")

                # Check for trigger word
                if TRIGGER_WORD in text:
                    print(f"\n🚨 TRIGGER WORD DETECTED: '{TRIGGER_WORD}'")
                    print("📡 Sending SOS to backend...\n")
                    trigger_sos()

            except sr.WaitTimeoutError:
                # No speech detected, keep listening
                print("... still listening")
            except sr.UnknownValueError:
                # Couldn't understand audio, keep listening
                print("... couldn't understand, still listening")
            except sr.RequestError as e:
                print(f"❌ Speech recognition error: {e}")
            except KeyboardInterrupt:
                print("\n🛑 Stopped listening. Stay safe!")
                break


def trigger_sos():
    """Send SOS signal to Flask backend"""
    try:
        # For now sending without GPS (GPS comes from browser)
        # In real use, browser sends GPS separately
        response = requests.post(
            BACKEND_URL,
            json={
                "latitude": "Unknown",
                "longitude": "Unknown",
                "source": "voice_trigger"
            },
            headers={"Content-Type": "application/json"}
        )

        if response.status_code == 200:
            print("✅ SOS sent successfully!")
            print(f"   Response: {response.json()['message']}")
        else:
            print(f"❌ SOS failed: {response.text}")

    except Exception as e:
        print(f"❌ Could not reach backend: {e}")
        print("   Make sure app.py is running (python app.py)")


if __name__ == '__main__':
    listen_for_trigger()