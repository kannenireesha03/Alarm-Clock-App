import tkinter as tk
from tkinter import messagebox
import time
import threading
import winsound  # Windows built-in sound

def set_alarm():
    alarm_time = f"{hour.get()}:{minute.get()}:{second.get()}"
    messagebox.showinfo("Alarm Set", f"Alarm set for {alarm_time}")

    def alarm_thread():
        while True:
            current_time = time.strftime("%H:%M:%S")
            if current_time == alarm_time:
                for _ in range(5):  # Beep 5 times
                    winsound.Beep(1000, 1000)
                break
            time.sleep(1)

    threading.Thread(target=alarm_thread, daemon=True).start()

# GUI
root = tk.Tk()
root.title("Colorful Alarm Clock")
root.geometry("400x200")
root.configure(bg="#FFD700")  # Golden background

tk.Label(root, text="Hour", font=("Arial", 12), bg="#FFD700").place(x=70, y=20)
tk.Label(root, text="Minute", font=("Arial", 12), bg="#FFD700").place(x=170, y=20)
tk.Label(root, text="Second", font=("Arial", 12), bg="#FFD700").place(x=270, y=20)

hour = tk.StringVar()
minute = tk.StringVar()
second = tk.StringVar()

hour.set("00")
minute.set("00")
second.set("00")

tk.Entry(root, textvariable=hour, width=5, font=("Arial", 14)).place(x=70, y=50)
tk.Entry(root, textvariable=minute, width=5, font=("Arial", 14)).place(x=170, y=50)
tk.Entry(root, textvariable=second, width=5, font=("Arial", 14)).place(x=270, y=50)

tk.Button(root, text="Set Alarm", font=("Arial", 14), bg="#FF4500", fg="white", command=set_alarm).place(x=140, y=100)

root.mainloop()
