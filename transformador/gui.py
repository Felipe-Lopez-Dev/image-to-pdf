"""
transformador.gui
----------------
Aplicacion de escritorio offline para convertir multiples imagenes en un unico PDF.
"""

from __future__ import annotations

import threading
from pathlib import Path
from tkinter import Button, Label, StringVar, Tk, filedialog, messagebox, ttk

from transformador.core import SUPPORTED_FORMATS, images_to_pdf


class ImageToPDFApp:
    def __init__(self, root: Tk) -> None:
        self.root = root
        self.root.title("Image to PDF Converter - Offline")
        self.root.geometry("500x350")
        self.root.resizable(False, False)

        self.image_list: list[str] = []
        self.output_path: str = ""

        self.status_text = StringVar()
        self.status_text.set("Selecciona imagenes o una carpeta.")

        self.create_widgets()

    # ---------------------------------------------------------
    # UI
    # ---------------------------------------------------------

    def create_widgets(self) -> None:
        Label(
            self.root,
            text="Convertidor de Imagenes a PDF",
            font=("Arial", 16, "bold"),
        ).pack(pady=15)

        Button(
            self.root,
            text="Seleccionar Imagenes",
            width=25,
            command=self.select_images,
        ).pack(pady=5)

        Button(
            self.root,
            text="Seleccionar Carpeta",
            width=25,
            command=self.select_folder,
        ).pack(pady=5)

        Button(
            self.root,
            text="Elegir Ubicacion del PDF",
            width=25,
            command=self.select_output,
        ).pack(pady=5)

        Button(
            self.root,
            text="Convertir a PDF",
            width=25,
            command=self.start_conversion,
        ).pack(pady=20)

        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            length=400,
            mode="determinate",
        )
        self.progress.pack(pady=10)

        Label(
            self.root,
            textvariable=self.status_text,
            wraplength=450,
        ).pack(pady=10)

    # ---------------------------------------------------------
    # FILE SELECTION
    # ---------------------------------------------------------

    def select_images(self) -> None:
        files = filedialog.askopenfilenames(
            title="Selecciona imagenes",
            filetypes=[("Imagenes", "*.jpg *.jpeg *.png *.webp *.bmp *.tiff")],
        )

        if files:
            self.image_list = sorted(files)
            self.status_text.set(f"{len(self.image_list)} imagenes seleccionadas.")

    def select_folder(self) -> None:
        folder = filedialog.askdirectory(title="Selecciona carpeta")

        if folder:
            images = [
                str(path)
                for path in Path(folder).iterdir()
                if path.is_file() and path.suffix.lower() in SUPPORTED_FORMATS
            ]

            if not images:
                messagebox.showwarning("Advertencia", "No se encontraron imagenes compatibles.")
                return

            images.sort()
            self.image_list = images
            self.status_text.set(
                f"{len(self.image_list)} imagenes encontradas en la carpeta."
            )

    def select_output(self) -> None:
        file = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF", "*.pdf")],
            title="Guardar PDF como",
        )

        if file:
            self.output_path = file
            self.status_text.set(f"PDF se guardara en:\n{file}")

    # ---------------------------------------------------------
    # CONVERSION
    # ---------------------------------------------------------

    def start_conversion(self) -> None:
        if not self.image_list:
            messagebox.showerror("Error", "No hay imagenes seleccionadas.")
            return

        if not self.output_path:
            messagebox.showerror("Error", "Selecciona ubicacion para guardar el PDF.")
            return

        thread = threading.Thread(target=self.convert_images, daemon=True)
        thread.start()

    def _update_progress(self, value: int, total: int, _: str, ok: bool) -> None:
        def _apply() -> None:
            self.progress["maximum"] = total
            self.progress["value"] = value
            if not ok:
                self.status_text.set("Se omitio una imagen por error.")

        self.root.after(0, _apply)

    def _set_status(self, message: str) -> None:
        self.root.after(0, lambda: self.status_text.set(message))

    def convert_images(self) -> None:
        try:
            self._set_status("Convirtiendo imagenes...")
            converted = images_to_pdf(
                self.image_list,
                self.output_path,
                progress_callback=self._update_progress,
            )
            self._set_status("Conversion finalizada.")
            messagebox.showinfo("Exito", f"PDF creado correctamente ({converted} paginas).")
        except Exception as exc:
            self._set_status("Error durante la conversion.")
            messagebox.showerror("Error", f"Ocurrio un error:\n{exc}")


def main() -> None:
    root = Tk()
    ImageToPDFApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
