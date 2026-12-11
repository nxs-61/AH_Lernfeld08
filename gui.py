
import tkinter as tk

# Hauptfenster erstellen
fenster = tk.Tk()
fenster.title("BrainBusters")
fenster.geometry("800x500")
fenster.configure(bg="#101827")

# Überschrift
titel = tk.Label(
    fenster,
    text="BRAINBUSTERS",
    font=("Arial", 30, "bold"),
    fg="white",
    bg="#101827"
)
titel.pack(pady=50)

# Begrüßung
begrüßung = tk.Label(
    fenster,
    text="Willkommen beim Quizspiel!",
    font=("Arial", 16),
    fg="#38BDF8",
    bg="#101827"
)
begrüßung.pack(pady=10)

# Startbutton
start_button = tk.Button(
    fenster,
    text="Spiel starten",
    font=("Arial", 14, "bold"),
    bg="#2563EB",
    fg="white",
    padx=30,
    pady=12
)
start_button.pack(pady=40)

# Fenster geöffnet halten
fenster.mainloop()
