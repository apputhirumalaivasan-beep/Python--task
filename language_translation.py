import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator


def translate_text():
    text = text_input.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    source = source_language.get()
    target = target_language.get()

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Translation Error", str(e))


# Main window
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("600x500")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="LANGUAGE TRANSLATION TOOL",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

# Enter Text
tk.Label(
    root,
    text="Enter Text:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40)

text_input = tk.Text(
    root,
    height=5,
    width=60,
    font=("Arial", 11)
)
text_input.pack(pady=10)

# Source Language
tk.Label(
    root,
    text="Source Language:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40)

source_language = ttk.Combobox(
    root,
    values=["english", "tamil", "hindi", "telugu", "malayalam"],
    state="readonly",
    width=30
)
source_language.set("english")
source_language.pack(pady=5)

# Target Language
tk.Label(
    root,
    text="Target Language:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40)

target_language = ttk.Combobox(
    root,
    values=["english", "tamil", "hindi", "telugu", "malayalam"],
    state="readonly",
    width=30
)
target_language.set("tamil")
target_language.pack(pady=5)

# Translate Button
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    command=translate_text,
    font=("Arial", 12, "bold"),
    padx=20,
    pady=8
)
translate_button.pack(pady=15)

# Output
tk.Label(
    root,
    text="Translated Text:",
    font=("Arial", 12, "bold")
).pack(anchor="w", padx=40)

output_text = tk.Text(
    root,
    height=5,
    width=60,
    font=("Arial", 11)
)
output_text.pack(pady=10)

root.mainloop()