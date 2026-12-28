import tkinter as tk

root = tk.Tk()
root.title("SHINE AI 7.0")
root.geometry("360x650")
root.configure(bg="#101020")

title = tk.Label(
    root,
    text="SHINE AI 7.0",
    font=("Arial", 22, "bold"),
    fg="#bb88ff",
    bg="#101020"
)
title.pack(pady=15)

chat = tk.Text(
    root,
    bg="#19192c",
    fg="white",
    font=("Arial", 12),
    wrap="word"
)
chat.pack(fill="both", expand=True, padx=10)

entry = tk.Entry(
    root,
    font=("Arial", 14),
    bg="#25253a",
    fg="white"
)
entry.pack(fill="x", padx=10, pady=10)

def send():
    message = entry.get().strip()
    if not message:
        return

    chat.insert("end", "You: " + message + "\n")
    chat.insert("end", "SHINE AI: မင်္ဂလာပါ။ SHINE AI ပါ။\n\n")
    entry.delete(0, "end")

button = tk.Button(
    root,
    text="SEND",
    command=send,
    bg="#7744cc",
    fg="white"
)
button.pack(pady=10)

root.mainloop()
