import tkinter as tk
from tkinter import messagebox
import time
import threading

def start_timer():
    try:
        total_seconds = int(entry.get())
        if total_seconds <= 0:
            messagebox.showwarning("Warning", "Enter a positive number")
            return
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    def countdown():
        for x in range(total_seconds, 0, -1):
            seconds = x % 60
            minutes = (x // 60) % 60
            hours = x // 3600
            time_display.config(text=f"{hours:02}:{minutes:02}:{seconds:02}")
            time.sleep(1)
        time_display.config(text="00:00:00")
        messagebox.showinfo("Timer", "Time's up!")

    threading.Thread(target=countdown, daemon=True).start()

# GUI setup
root = tk.Tk()
root.title("Countdown Timer")
root.geometry("300x200")
root.resizable(False, False)

tk.Label(root, text="Enter time in seconds:").pack(pady=10)
entry = tk.Entry(root, width=10, justify="center")
entry.pack()

time_display = tk.Label(root, text="00:00:00", font=("Arial", 30))
time_display.pack(pady=20)

start_button = tk.Button(root, text="Start", command=start_timer)
start_button.pack(pady=10)

root.mainloop()
