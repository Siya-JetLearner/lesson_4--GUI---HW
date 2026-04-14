
import tkinter as tk


window = tk.Tk()
window.title("Control Panel")


top_frame = tk.Frame(window)
top_frame.pack()


bottom_frame = tk.Frame(window)
bottom_frame.pack(side=tk.BOTTOM)


start_button = tk.Button(top_frame, text="Start")
start_button.pack(side=tk.LEFT)

stop_button = tk.Button(top_frame, text="Stop", fg="red")
stop_button.pack(side=tk.LEFT)


settings_button = tk.Button(bottom_frame, text="Settings")
settings_button.pack(side=tk.LEFT)

exit_button = tk.Button(bottom_frame, text="Exit", fg="red")
exit_button.pack(side=tk.LEFT)


window.mainloop()
