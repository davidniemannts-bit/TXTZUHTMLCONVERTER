import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

BG = "#EAF5FF"
CARD = "#FFFFFF"
BLUE = "#2585D8"
BLUE_DARK = "#1769AA"
TEXT = "#173B63"
MUTED = "#607D98"

selected_file = None


def choose_file():
    global selected_file
    path = filedialog.askopenfilename(
        title="TXT-Datei mit HTML-Code auswählen",
        filetypes=[("Textdateien", "*.txt"), ("Alle Dateien", "*.*")]
    )
    if path:
        selected_file = Path(path)
        filename_var.set(selected_file.name)
        status_var.set("Datei bereit. Du kannst sie jetzt als HTML speichern.")
        save_button.config(state="normal")


def read_text_file(path):
    data = path.read_bytes()
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252")


def convert():
    if selected_file is None:
        return
    try:
        content = read_text_file(selected_file)
        output = filedialog.asksaveasfilename(
            title="HTML-Datei speichern",
            initialdir=str(selected_file.parent),
            initialfile=selected_file.stem + ".html",
            defaultextension=".html",
            filetypes=[("HTML-Dateien", "*.html"), ("Alle Dateien", "*.*")]
        )
        if not output:
            return
        output_path = Path(output)
        if output_path.suffix.lower() != ".html":
            output_path = output_path.with_suffix(".html")
        output_path.write_text(content, encoding="utf-8", newline="")
        status_var.set("Gespeichert: " + output_path.name)
        messagebox.showinfo(
            "Erfolgreich gespeichert",
            "Die HTML-Datei wurde erstellt. Der vorhandene Text wurde nicht "
            "in zusätzliches HTML umgewandelt."
        )
    except (OSError, UnicodeError) as error:
        messagebox.showerror("Dateifehler", "Die Datei konnte nicht verarbeitet werden.\n\n" + str(error))
    except Exception as error:
        messagebox.showerror("Unerwarteter Fehler", str(error))


root = tk.Tk()
root.title("TXT zu HTML")
root.geometry("620x460")
root.minsize(520, 400)
root.configure(bg=BG)

style = ttk.Style(root)
try:
    style.theme_use("clam")
except tk.TclError:
    pass
style.configure("TButton", font=("Segoe UI", 11), padding=(16, 11))
style.configure("Primary.TButton", font=("Segoe UI", 11, "bold"), padding=(18, 13))
style.map("Primary.TButton",
          background=[("!disabled", BLUE), ("active", BLUE_DARK)],
          foreground=[("!disabled", "white")])

outer = tk.Frame(root, bg=BG, padx=34, pady=28)
outer.pack(fill="both", expand=True)

tk.Label(outer, text="TXT → HTML", font=("Segoe UI", 30, "bold"),
         bg=BG, fg=TEXT).pack(anchor="w")
tk.Label(outer, text="HTML-Quelltext aus einer TXT-Datei als .html speichern",
         font=("Segoe UI", 11), bg=BG, fg=MUTED).pack(anchor="w", pady=(5, 24))

card = tk.Frame(outer, bg=CARD, padx=24, pady=24,
                highlightthickness=1, highlightbackground="#D6E8F7")
card.pack(fill="x")
tk.Label(card, text="1. TXT-Datei auswählen", font=("Segoe UI", 14, "bold"),
         bg=CARD, fg=TEXT).pack(anchor="w", pady=(0, 12))
ttk.Button(card, text="TXT-Datei öffnen", command=choose_file).pack(anchor="w")

filename_var = tk.StringVar(value="Noch keine Datei ausgewählt")
tk.Label(card, textvariable=filename_var, font=("Segoe UI", 10),
         bg=CARD, fg=MUTED, wraplength=480, justify="left").pack(anchor="w", pady=(13, 0))

tk.Label(outer, text="2. Als HTML-Datei speichern",
         font=("Segoe UI", 14, "bold"), bg=BG, fg=TEXT).pack(anchor="w", pady=(24, 10))
save_button = ttk.Button(outer, text="Als HTML speichern",
                         style="Primary.TButton", command=convert, state="disabled")
save_button.pack(anchor="w")

status_var = tk.StringVar(value="Wähle zuerst eine TXT-Datei aus.")
tk.Label(outer, textvariable=status_var, font=("Segoe UI", 9),
         bg=BG, fg=MUTED, wraplength=520, justify="left").pack(anchor="w", pady=(20, 0))
tk.Label(outer, text="Hinweis: Das Programm ergänzt oder verändert keine HTML-Tags.",
         font=("Segoe UI", 9), bg=BG, fg=MUTED).pack(side="bottom", anchor="w", pady=(18, 0))

root.mainloop()
