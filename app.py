import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

from tkinterdnd2 import DND_FILES, TkinterDnD

from bookmarks import NoBookmarksError, extract_markdown_lines

APP_TITLE = "Marcadores PDF -> Markdown"


class App:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("640x520")
        self.root.minsize(480, 360)

        self.status_var = tk.StringVar(
            value="Arrastra un PDF aqui o usa el boton de abajo."
        )

        top = tk.Frame(root, padx=10, pady=10)
        top.pack(fill="x")

        tk.Button(top, text="Seleccionar PDF...", command=self.choose_file).pack(
            side="left"
        )
        tk.Button(
            top, text="Copiar al portapapeles", command=self.copy_to_clipboard
        ).pack(side="left", padx=8)

        self.text = scrolledtext.ScrolledText(root, wrap="word", font=("Consolas", 10))
        self.text.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        status_bar = tk.Label(
            root, textvariable=self.status_var, anchor="w", relief="sunken", padx=6
        )
        status_bar.pack(fill="x", side="bottom")

        for widget in (self.text, root):
            widget.drop_target_register(DND_FILES)
            widget.dnd_bind("<<Drop>>", self.on_drop)

    def on_drop(self, event):
        paths = self.root.tk.splitlist(event.data)
        if paths:
            self.load_pdf(paths[0])

    def choose_file(self):
        path = filedialog.askopenfilename(
            title="Selecciona un PDF",
            filetypes=[("Archivos PDF", "*.pdf")],
        )
        if path:
            self.load_pdf(path)

    def load_pdf(self, path):
        if not path.lower().endswith(".pdf"):
            messagebox.showerror(APP_TITLE, "El archivo debe ser un PDF.")
            return
        if not os.path.isfile(path):
            messagebox.showerror(APP_TITLE, f"No se encontro el archivo:\n{path}")
            return

        try:
            lines = extract_markdown_lines(path)
        except NoBookmarksError:
            self.text.delete("1.0", "end")
            self.status_var.set(
                f"'{os.path.basename(path)}' no tiene marcadores (navmap)."
            )
            return
        except Exception as exc:
            messagebox.showerror(APP_TITLE, f"No se pudo leer el PDF:\n{exc}")
            return

        content = "\n".join(lines)
        self.text.delete("1.0", "end")
        self.text.insert("1.0", content)
        self.status_var.set(
            f"{len(lines)} marcadores extraidos de '{os.path.basename(path)}'."
        )

    def copy_to_clipboard(self):
        content = self.text.get("1.0", "end-1c")
        if not content.strip():
            self.status_var.set("No hay nada que copiar todavia.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        self.root.update()
        self.status_var.set("Copiado al portapapeles.")


def main():
    root = TkinterDnD.Tk()
    app = App(root)

    if len(sys.argv) > 1:
        root.after(100, lambda: app.load_pdf(sys.argv[1]))

    root.mainloop()


if __name__ == "__main__":
    main()
