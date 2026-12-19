import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

BLUE = "#2585D8"
BG = "#EAF5FF"
DARK = "#173B63"

selected_file = None


def choose_file():
    global selected_file

    path = filedialog.askopenfilename(
        title="TXT-Datei auswählen",
        filetypes=[
            ("Textdateien", "*.txt"),
            ("Alle Dateien", "*.*")
        ]
    )

    if path:
        selected_file = Path(path)
        filename.config(text=selected_file.name)
        save_button.config(state="normal")


def convert():
    if not selected_file:
        return

    try:
        raw = selected_file.read_bytes()

        try:
            content = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            content = raw.decode("cp1252")

        output = filedialog.asksaveasfilename(
            title="HTML-Datei speichern",
            defaultextension=".html",
            initialfile=selected_file.stem + ".html",
            filetypes=[("HTML-Dateien", "*.html")]
        )

        if not output:
            return

        Path(output).write_text(
            content,
            encoding="utf-8",
            newline=""
        )

        messagebox.showinfo(
            "Erfolgreich",
            "Deine HTML-Datei wurde erstellt!"
        )

    except Exception as error:
        messagebox.showerror("Fehler", str(error))


root = tk.Tk()
root.title("TXT zu HTML Converter")
root.geometry("600x430")
root.minsize(500, 380)
root.configure(bg=BG)

tk.Label(
    root,
    text="TXT → HTML",
    font=("Segoe UI", 30, "bold"),
    bg=BG,
    fg=DARK
).pack(pady=(35, 5))

tk.Label(
    root,
    text="Dein moderner HTML-Code-Konverter",
    font=("Segoe UI", 12),
    bg=BG,
    fg="#54718D"
).pack(pady=(0, 30))

card = tk.Frame(root, bg="white", padx=25, pady=25)
card.pack(fill="x", padx=40)

tk.Label(
    card,
    text="Datei auswählen",
    font=("Segoe UI", 15, "bold"),
    bg="white",
    fg=DARK
).pack(pady=(0, 10))

tk.Button(
    card,
    text="TXT-Datei öffnen",
    command=choose_file,
    font=("Segoe UI", 11),
    bg="#EAF5FF",
    fg=BLUE,
    relief="flat",
    padx=20,
    pady=12,
    cursor="hand2"
).pack()

filename = tk.Label(
    card,
    text="Noch keine Datei ausgewählt",
    font=("Segoe UI", 10),
    bg="white",
    fg="#71869B"
)
filename.pack(pady=15)

save_button = tk.Button(
    root,
    text="Als HTML speichern",
    command=convert,
    font=("Segoe UI", 12, "bold"),
    bg=BLUE,
    fg="white",
    relief="flat",
    padx=30,
    pady=14,
    cursor="hand2",
    state="disabled"
)
save_button.pack(pady=25)

tk.Label(
    root,
    text="Dein HTML-Code bleibt erhalten.",
    font=("Segoe UI", 9),
    bg=BG,
    fg="#54718D"
).pack(side="bottom", pady=15)

root.mainloop()
