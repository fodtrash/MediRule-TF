"""Plan de validacion automatizado de MediRule.

Ejecuta tres niveles de pruebas, alineados con el plan de validacion
del informe:

  Nivel 1 - Front end: los programas con errores sintacticos o
            semanticos deben ser RECHAZADOS con el mensaje esperado.
  Nivel 2 - Compilacion: los programas validos deben compilar hasta
            ejecutable nativo sin errores.
  Nivel 3 - Comportamiento clinico: el ejecutable, alimentado con
            casos de pacientes conocidos, debe producir exactamente
            el nivel de riesgo y las recomendaciones esperadas.

Uso:
    python tests/run_validation.py
"""

import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PYTHON = sys.executable

passed = 0
failed = 0


def check(name: str, ok: bool, detail: str = ""):
    global passed, failed
    if ok:
        passed += 1
        print(f"  [PASA ] {name}")
    else:
        failed += 1
        print(f"  [FALLA] {name}  {detail}")


def compile_source(example: str, extra: list[str] | None = None):
    """Invoca el compilador y devuelve (returncode, salida)."""
    cmd = [PYTHON, str(BASE / "src" / "main.py"), str(BASE / "examples" / example)]
    cmd += extra or []
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, result.stdout + result.stderr


def run_binary(name: str, stdin_values: list[str]):
    """Ejecuta un binario compilado alimentando las entradas por stdin."""
    exe = BASE / "build" / name
    if not exe.exists() and exe.with_suffix(".exe").exists():
        exe = exe.with_suffix(".exe")  # Windows

    if not exe.exists():
        # El binario no se genero (fallo el Nivel 2): las pruebas que
        # dependen de el deben FALLAR, no detener toda la suite.
        return ""

    result = subprocess.run(
        [str(exe)],
        input="\n".join(stdin_values) + "\n",
        capture_output=True,
        text=True,
    )
    return result.stdout


print("=" * 60)
print("PLAN DE VALIDACION - MediRule")
print("=" * 60)

# Nivel 1: el front end rechaza programas invalidos

print("\nNivel 1: deteccion de errores (front end)")

code, out = compile_source("error_sintactico.mrl")
check("error sintactico detectado", code != 0 and "Error sintactico" in out)

code, out = compile_source("error_variable_no_declarada.mrl")
check("variable no declarada detectada", code != 0 and "no fue declarada" in out)

code, out = compile_source("error_tipos_incompatibles.mrl")
check(
    "tipos incompatibles detectados (3 errores)",
    code != 0 and out.count("Error semantico") == 3,
)

code, out = compile_source("error_asignar_entrada.mrl")
check("entrada de solo lectura protegida", code != 0 and "solo lectura" in out)

code, out = compile_source("error_duplicado.mrl")
check("declaracion duplicada detectada", code != 0 and "ya fue declarado" in out)

# Nivel 2: los programas validos compilan

print("\nNivel 2: compilacion de programas validos (back end)")

code, out = compile_source("riesgo_diabetes.mrl")
check("riesgo_diabetes.mrl compila a ejecutable", code == 0 and "Ejecutable generado" in out)

code, out = compile_source("ajuste_glucemico.mrl")
check("ajuste_glucemico.mrl compila a ejecutable", code == 0 and "Ejecutable generado" in out)

code, out = compile_source("riesgo_diabetes.mrl", ["--emit-ir", "-o", str(BASE / "build" / "ir_check")])
check("emision de LLVM IR (--emit-ir)", code == 0 and (BASE / "build" / "ir_check.ll").exists())

# Nivel 3: casos clinicos de prueba

print("\nNivel 3: validacion clinica del ejecutable")

# Caso A: paciente critico (todos los factores de riesgo activos)
# glucosa=150.5, hba1c=9.5, presion=150, imc=32.5, edad=65, hipertension=si
out = run_binary("riesgo_diabetes", ["150.5", "9.5", "150", "32.5", "65", "1"])
check("caso critico -> RESULTADO CRITICO", "CRITICO" in out)
check("caso critico -> 5 recomendaciones", out.count("[RECOMENDACION]") == 5)

# Caso B: paciente sano (sin factores de riesgo)
out = run_binary("riesgo_diabetes", ["90.0", "5.2", "115", "23.0", "35", "0"])
check("caso sano -> RESULTADO BAJO", "BAJO" in out)
check("caso sano -> 0 recomendaciones", out.count("[RECOMENDACION]") == 0)

# Caso C: prediabetes (glucosa 100-125, sin criterios de diabetes)
out = run_binary("riesgo_diabetes", ["110.0", "6.0", "120", "27.0", "45", "0"])
check("caso prediabetes -> recomienda estilo de vida", "prediabetes" in out)

# Caso D: riesgo moderado (solo obesidad: puntaje 2)
out = run_binary("riesgo_diabetes", ["95.0", "5.5", "120", "31.0", "40", "0"])
check("caso moderado -> RESULTADO MODERADO", "MODERADO" in out)

# Caso E: aritmetica con promocion de tipos (hiperglucemia: 20 + 20*0.1 = 22.00)
out = run_binary("ajuste_glucemico", ["220.0", "20", "0"])
check("hiperglucemia -> dosis 22.00", "22.00" in out)

# Caso F: hipoglucemia (20 - 20*0.2 = 16.00, dos recomendaciones)
out = run_binary("ajuste_glucemico", ["55.0", "20", "1"])
check("hipoglucemia -> dosis 16.00", "16.00" in out)
check("hipoglucemia -> alerta de carbohidratos", "carbohidratos" in out)

# Resumen

print("\n" + "=" * 60)
print(f"RESULTADO: {passed} pruebas pasaron, {failed} fallaron")
print("=" * 60)
sys.exit(1 if failed else 0)
