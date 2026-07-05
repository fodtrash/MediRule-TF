"""Backend nativo: convierte el LLVM IR generado por codegen.py en un ejecutable."""

import platform
import shutil
import subprocess
from pathlib import Path

from llvmlite import binding as llvm


def _find_compiler() -> str:
    compiler = shutil.which("gcc") or shutil.which("clang") or shutil.which("cc")
    if compiler is None:
        raise RuntimeError(
            "No se encontro gcc/clang para enlazar el ejecutable.\n"
            "  - Linux/WSL: sudo apt install build-essential\n"
            "  - Windows nativo: instalar llvm-mingw "
            "(winget install MartinStorsjo.LLVM-MinGW.UCRT) y reabrir la terminal.\n"
            "  Alternativa recomendada: usar WSL."
        )
    return compiler


def _compiler_triple(compiler: str) -> str | None:
    try:
        result = subprocess.run(
            [compiler, "-dumpmachine"], capture_output=True, text=True, timeout=15
        )
        return result.stdout.strip() or None
    except Exception:
        return None


def compile_to_executable(module_ir: str, output: Path, keep_ir: bool = True) -> Path:
    llvm.initialize_native_target()
    llvm.initialize_native_asmprinter()

    output = Path(output)
    if platform.system() == "Windows" and output.suffix != ".exe":
        output = output.with_suffix(".exe")
    output.parent.mkdir(parents=True, exist_ok=True)

    compiler = _find_compiler()

    mod = llvm.parse_assembly(module_ir)
    mod.verify()

    # El triple del objeto debe coincidir con el que espera el enlazador
    # (en Windows, llvmlite asume MSVC pero MinGW espera ...-windows-gnu).
    triple = _compiler_triple(compiler) or llvm.get_default_triple()
    try:
        target = llvm.Target.from_triple(triple)
    except RuntimeError:
        triple = llvm.get_default_triple()
        target = llvm.Target.from_triple(triple)

    target_machine = target.create_target_machine(opt=2, reloc="pic")
    mod.triple = triple

    pto = llvm.create_pipeline_tuning_options(speed_level=2)
    pb = llvm.create_pass_builder(target_machine, pto)
    pb.getModulePassManager().run(mod, pb)

    ll_path = output.with_suffix(".ll")
    ll_path.write_text(str(mod), encoding="utf-8")

    obj_path = output.with_suffix(".o")
    obj_path.write_bytes(target_machine.emit_object(mod))

    link_cmd = [compiler, str(obj_path), "-o", str(output)]
    if platform.system() == "Linux":
        link_cmd.append("-no-pie")

    result = subprocess.run(link_cmd, capture_output=True, text=True)

    if result.returncode != 0:
        # clang acepta el .ll directamente; sirve de respaldo si el enlace del objeto falla.
        fallback = subprocess.run(
            [compiler, str(ll_path), "-o", str(output)],
            capture_output=True,
            text=True,
        )
        if fallback.returncode != 0:
            raise RuntimeError(
                "Fallo el enlace del ejecutable.\n"
                f"--- Enlace del objeto ---\n{result.stderr}\n"
                f"--- Compilacion directa del IR ---\n{fallback.stderr}"
            )

    obj_path.unlink(missing_ok=True)
    if not keep_ir:
        ll_path.unlink(missing_ok=True)
    return output
