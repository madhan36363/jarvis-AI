from tkinter import *
from PIL import Image, ImageTk, ImageSequence
import threading
import gc
import sys
from modules.voice_engine import speak
from modules.recognizer import listen_command
from modules.commands import execute_command

# === Log all output to a file for debugging with UTF-8 ===
sys.stdout = open('logs.txt', 'a', encoding='utf-8')  # append mode
sys.stderr = sys.stdout

# === AI Animation ===
def animate_ai():
    global ai_frame_index
    frame = ai_frames[ai_frame_index]
    ai_label.configure(image=frame)
    ai_frame_index = (ai_frame_index + 1) % len(ai_frames)
    root.after(100, animate_ai)

# === Voice Command Handling Loop ===
def handle_command_loop():
    print("🔁 Starting continuous listening loop")
    while True:
        try:
            update_label("🎤 Listening...")
            command = listen_command()
            if command:
                print(f"🧠 Recognized: {command}")
                update_label(f"🧠 You said: {command}")
                if command.lower() in ["exit", "quit", "close butler"]:
                    speak("Goodbye, Madhan!")
                    update_label("👋 Exiting soon...")
                    break
                execute_command(command)
            else:
                print("⚠️ Didn't catch that.")
                update_label("⚠️ Didn't catch that.")
                speak("Sorry, I didn't catch that.")
        except Exception as e:
            print("🔴 Error in command loop:", e)
            update_label("❌ Something went wrong.")
            speak("Something went wrong.")
        finally:
            gc.collect()
    # Gracefully quit after a moment
    root.after(1000, root.quit)

# === Run in Background Thread ===
def listen_loop_in_thread():
    btn_listen.config(state=DISABLED)
    threading.Thread(target=handle_command_loop, daemon=True).start()

def update_label(text):
    status_label.config(text=text)

def close_window():
    root.quit()

# === GUI Setup ===
if __name__ == "__main__":
    root = Tk()
    root.title("🤖 Personal PC Butler")
    root.geometry("500x420")
    root.configure(bg="#1e1e2f")
    root.resizable(False, False)

    # === Load AI Animation GIF (larger size) ===
    ai_image = Image.open("assets/ai_rotate.gif")
    ai_frames = [ImageTk.PhotoImage(frame.copy().resize((150, 150))) for frame in ImageSequence.Iterator(ai_image)]
    ai_frame_index = 0

    ai_label = Label(root, bg="#1e1e2f")
    ai_label.pack(pady=(30, 10))
    animate_ai()

    # === Labels and Buttons ===
    header = Label(root, text="👋 Hello, Madhan!", font=("Segoe UI", 18, "bold"), bg="#1e1e2f", fg="#ffffff")
    header.pack()

    status_label = Label(root, text="Ready for your command...", font=("Segoe UI", 12), bg="#1e1e2f", fg="#00ffaa")
    status_label.pack(pady=10)

    # === Rounded Button Creator ===
    def create_rounded_button(master, text, button_ref, command, bg, fg, x, y):
        canvas = Canvas(master, width=200, height=50, bg="#1e1e2f", highlightthickness=0)
        canvas.place(x=x, y=y)
        canvas.create_oval(5, 5, 45, 45, fill=bg, outline=bg)
        canvas.create_rectangle(25, 5, 175, 45, fill=bg, outline=bg)
        canvas.create_oval(155, 5, 195, 45, fill=bg, outline=bg)
        btn_text = canvas.create_text(100, 25, text=text, fill=fg, font=("Segoe UI", 12, "bold"))
        canvas.bind("<Button-1>", lambda e: command())
        canvas.tag_bind(btn_text, "<Button-1>", lambda e: command())
        button_ref.append(canvas)

    # === Buttons ===
    btn_listen = []
    create_rounded_button(root, "🎤 Speak", btn_listen, listen_loop_in_thread, "#00ffaa", "#000000", 150, 280)
    create_rounded_button(root, "❌ Exit", [], close_window, "#ff5555", "#ffffff", 150, 340)

    btn_listen = btn_listen[0]  # Reference to listen button canvas

    print("✅ GUI loaded and running.")
    root.mainloop()
