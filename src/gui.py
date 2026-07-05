"""Interfaz grafica (Tkinter) para ejecutar protocolos compilados.

Genera el formulario a partir de las entradas del protocolo, compila el
binario si hace falta y lo ejecuta. Uso: python src/gui.py [protocolo.mrl]
"""

import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from main import parse_file
from semantic_analyzer import SemanticAnalyzer

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = BASE_DIR / "examples" / "riesgo_diabetes.mrl"

def load_protocol(source: Path):
    """Devuelve (nombre, entradas, errores). Las entradas van en orden de
    declaracion, el mismo en que el ejecutable las pide por stdin."""
    tree, _, syntax_errors = parse_file(source)
    if syntax_errors:
        return None, [], syntax_errors

    analyzer = SemanticAnalyzer()
    analyzer.visit(tree)
    if analyzer.errors:
        return None, [], [str(e) for e in analyzer.errors]

    protocol = tree.protocolDecl(0)
    name = protocol.ID().getText()
    entradas = [(s.name, s.type_) for s in analyzer.symtab.entries()]
    return name, entradas, []

def ensure_compiled(source: Path) -> Path:
    """Compila el protocolo si el ejecutable no existe o esta desactualizado."""
    exe = BASE_DIR / "build" / source.stem
    if not exe.exists() and exe.with_suffix(".exe").exists():
        exe = exe.with_suffix(".exe")  # Windows

    if exe.exists() and exe.stat().st_mtime >= source.stat().st_mtime:
        return exe

    result = subprocess.run(
        [sys.executable, str(BASE_DIR / "src" / "main.py"), str(source), "-o", str(exe)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stdout + result.stderr)

    # backend.py agrega .exe en Windows; se resuelve la ruta final.
    if not exe.exists() and exe.with_suffix(".exe").exists():
        exe = exe.with_suffix(".exe")
    return exe

def run_protocol(exe: Path, values: list[str]) -> tuple[list[str], str]:
    """Ejecuta el binario y devuelve (recomendaciones, resultado)."""
    result = subprocess.run(
        [str(exe)],
        input="\n".join(values) + "\n",
        capture_output=True,
        text=True,
    )

    recommendations = []
    outcome = "(sin resultado)"
    for line in result.stdout.splitlines():
        line = line.strip()
        if line.startswith("[RECOMENDACION]"):
            recommendations.append(line.removeprefix("[RECOMENDACION]").strip())
        elif line.startswith("RESULTADO:"):
            outcome = line.removeprefix("RESULTADO:").strip()

    return recommendations, outcome

class MediRuleApp:
    """Ventana principal: formulario dinamico + panel de resultados."""

    def __init__(self, root: tk.Tk, source: Path):
        self.root = root
        self.source = source
        self.fields: list[tuple[str, str, tk.Variable]] = []

        root.title("MediRule - Evaluador de protocolos clinicos")
        root.geometry("640x560")
        root.minsize(560, 480)

        top = ttk.Frame(root, padding=10)
        top.pack(fill="x")

        self.title_var = tk.StringVar(value="(sin protocolo)")
        ttk.Label(top, textvariable=self.title_var,
                  font=("Segoe UI", 14, "bold")).pack(side="left")
        ttk.Button(top, text="Abrir protocolo...",
                   command=self.open_protocol).pack(side="right")

        form_frame = ttk.LabelFrame(root, text=" Datos del paciente ", padding=10)
        form_frame.pack(fill="x", padx=10, pady=5)
        self.form_frame = form_frame

        self.eval_button = ttk.Button(root, text="Evaluar paciente",
                                      command=self.evaluate)
        self.eval_button.pack(pady=8)

        result_frame = ttk.LabelFrame(root, text=" Evaluacion del protocolo ", padding=10)
        result_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.outcome_var = tk.StringVar(value="Ingrese los datos y presione Evaluar")
        self.outcome_label = tk.Label(result_frame, textvariable=self.outcome_var,
                                      font=("Segoe UI", 12, "bold"),
                                      wraplength=560, justify="left")
        self.outcome_label.pack(anchor="w", pady=(0, 8))

        self.reco_list = tk.Listbox(result_frame, font=("Segoe UI", 10), height=8)
        self.reco_list.pack(fill="both", expand=True)

        status = ttk.Label(root, text="MediRule - Teoria de Compiladores, UPC",
                           anchor="center", foreground="gray")
        status.pack(fill="x", pady=4)

        self.load_source(source)

    def open_protocol(self):
        path = filedialog.askopenfilename(
            initialdir=BASE_DIR / "examples",
            title="Abrir protocolo MediRule",
            filetypes=[("Protocolos MediRule", "*.mrl"), ("Todos", "*.*")],
        )
        if path:
            self.load_source(Path(path))

    def load_source(self, source: Path):
        name, entradas, errors = load_protocol(source)

        if errors:
            messagebox.showerror(
                "Protocolo invalido",
                "El archivo no paso el analisis del compilador:\n\n"
                + "\n".join(str(e) for e in errors[:8]),
            )
            return

        self.source = source
        self.title_var.set(f"Protocolo: {name}")
        self._build_form(entradas)
        self.outcome_var.set("Ingrese los datos y presione Evaluar")
        self.outcome_label.config(fg="black")
        self.reco_list.delete(0, "end")

    def _build_form(self, entradas):
        for widget in self.form_frame.winfo_children():
            widget.destroy()
        self.fields.clear()

        hints = {"entero": "numero entero", "decimal": "numero decimal",
                 "logico": ""}

        for row, (name, type_) in enumerate(entradas):
            label_text = name.replace("_", " ").capitalize()

            if type_ == "logico":
                var = tk.BooleanVar(value=False)
                check = ttk.Checkbutton(self.form_frame, text=label_text, variable=var)
                check.grid(row=row, column=0, columnspan=2, sticky="w", pady=3)
            else:
                var = tk.StringVar()
                ttk.Label(self.form_frame, text=f"{label_text}:").grid(
                    row=row, column=0, sticky="w", pady=3)
                entry = ttk.Entry(self.form_frame, textvariable=var, width=18)
                entry.grid(row=row, column=1, sticky="w", padx=8)
                ttk.Label(self.form_frame, text=hints[type_],
                          foreground="gray").grid(row=row, column=2, sticky="w")

            self.fields.append((name, type_, var))

        self.form_frame.columnconfigure(2, weight=1)

    def _collect_values(self) -> list[str] | None:
        """Valida el formulario y devuelve los valores en orden de stdin."""
        values = []
        for name, type_, var in self.fields:
            if type_ == "logico":
                values.append("1" if var.get() else "0")
                continue

            raw = var.get().strip().replace(",", ".")
            try:
                if type_ == "entero":
                    values.append(str(int(raw)))
                else:  # decimal
                    values.append(str(float(raw)))
            except ValueError:
                messagebox.showwarning(
                    "Dato invalido",
                    f"El campo '{name}' requiere un valor de tipo {type_}.",
                )
                return None
        return values

    def evaluate(self):
        values = self._collect_values()
        if values is None:
            return

        try:
            exe = ensure_compiled(self.source)
        except RuntimeError as error:
            messagebox.showerror("Error de compilacion", str(error))
            return

        recommendations, outcome = run_protocol(exe, values)

        self.outcome_var.set(f"RESULTADO: {outcome}")
        # Color segun severidad del texto (heuristica simple para la demo).
        text = outcome.upper()
        if "CRITICO" in text:
            self.outcome_label.config(fg="#b00020")
        elif "ALTO" in text:
            self.outcome_label.config(fg="#e65100")
        elif "MODERADO" in text:
            self.outcome_label.config(fg="#8a6d00")
        else:
            self.outcome_label.config(fg="#1b5e20")

        self.reco_list.delete(0, "end")
        if recommendations:
            for reco in recommendations:
                self.reco_list.insert("end", f"  - {reco}")
        else:
            self.reco_list.insert("end", "  (sin recomendaciones)")

def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    if not source.exists():
        print(f"Error: no existe el archivo '{source}'")
        return 1

    root = tk.Tk()
    try:
        ttk.Style().theme_use("clam")
    except tk.TclError:
        pass
    MediRuleApp(root, source)
    root.mainloop()
    return 0

if __name__ == "__main__":
    sys.exit(main())
