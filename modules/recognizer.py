import speech_recognition as sr

def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🔈 Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("🎧 Listening now...")

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
            print("✅ Audio captured, recognizing...")
            command = recognizer.recognize_google(audio)
            print("✅ Recognized:", command)
            return command.lower()
        
        except sr.WaitTimeoutError:
            print("🕒 Timeout: No speech detected.")
            return None
        except sr.UnknownValueError:
            print("❌ Could not understand audio.")
            return None
        except sr.RequestError as e:
            print(f"🔌 API Error: {e}")
            return None
        except Exception as e:
            print(f"🚨 Unexpected error in recognizer: {e}")
            return None
