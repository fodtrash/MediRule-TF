# SETUP — Cómo levantar, correr y presentar MediRule

Guía completa para dejar el proyecto funcionando desde cero y para ejecutar la demo de la sustentación.

---

## 1. Prerrequisitos

| Herramienta | Versión mínima | Para qué se usa |
|---|---|---|
| Python | 3.10+ | Todo el compilador está escrito en Python |
| Java (JRE/JDK) | 11+ | Solo para regenerar el parser con ANTLR (opcional: ya viene generado) |
| gcc o clang | cualquiera | Enlazar el código objeto que emite LLVM |
| pip | — | Instalar dependencias |

En Linux/WSL, si falta el enlazador:

```bash
sudo apt install build-essential
```

En Windows se recomienda usar **WSL** (llvmlite funciona mejor en Linux). En macOS basta con tener Xcode Command Line Tools (`xcode-select --install`).

## 2. Instalación

Desde la raíz del proyecto:

```bash
pip install -r requirements.txt
```

Esto instala:
- `antlr4-python3-runtime` — runtime de ANTLR para el lexer/parser generado
- `llvmlite` — bindings de LLVM para generar IR y compilar a código nativo

**Nada más.** El parser ya viene generado en `src/generated/`, así que no se necesita Java para correr el proyecto, solo para regenerarlo si se modifica la gramática.

## 3. Verificar que todo funciona (30 segundos)

```bash
python tests/run_validation.py
```

Deben pasar las 17 pruebas. Si eso pasa, todo el pipeline (lexer → parser → semántica → LLVM → ejecutable) está operativo.

## 4. Uso del compilador

### Compilar un protocolo a ejecutable

```bash
python src/main.py examples/riesgo_diabetes.mrl
```

Genera:
- `build/riesgo_diabetes` — el ejecutable nativo
- `build/riesgo_diabetes.ll` — el LLVM IR para inspección

### Ejecutar el protocolo compilado

```bash
./build/riesgo_diabetes
```

El programa pide los datos del paciente por consola y devuelve las recomendaciones y el nivel de riesgo.

### Otros modos del compilador

```bash
python src/main.py examples/riesgo_diabetes.mrl --check     # solo análisis (sin codegen)
python src/main.py examples/riesgo_diabetes.mrl --tokens    # ver tokens del lexer
python src/main.py examples/riesgo_diabetes.mrl --tree      # ver árbol sintáctico
python src/main.py examples/riesgo_diabetes.mrl --emit-ir   # solo generar el .ll
python src/main.py examples/riesgo_diabetes.mrl -o salida   # elegir ruta del ejecutable
```

### Interfaz gráfica (opcional, recomendada para la demo)

```bash
python src/gui.py                                   # abre el protocolo de diabetes por defecto
python src/gui.py examples/ajuste_glucemico.mrl     # o cualquier otro protocolo
```

La GUI parsea el protocolo con el mismo front end del compilador, **genera el formulario automáticamente** a partir de las `entradas` declaradas (checkbox para las lógicas), compila el binario si hace falta y lo ejecuta por detrás. El resultado se muestra con color según severidad y las recomendaciones en lista.

Requiere Tkinter, que viene con Python. Si en Linux no está: `sudo apt install python3-tk`.

## 5. Regenerar el parser (solo si se modifica la gramática)

El jar de ANTLR viene incluido en `tools/`. Desde la raíz:

```bash
java -jar tools/antlr-4.13.2-complete.jar -Dlanguage=Python3 -visitor \
     -o src/generated -Xexact-output-dir grammar/MediRule.g4
```

En Windows (PowerShell) es el mismo comando con rutas `\`.

## 6. Guion sugerido para la demo de sustentación

Orden recomendado (aprox. 5 minutos de demo):

**Paso 1 — Mostrar el lenguaje (1 min).** Abrir `examples/riesgo_diabetes.mrl` y explicar las 4 secciones: `entradas` (datos del paciente, solo lectura), `variables` (estado interno), `reglas` (decisiones `si ... entonces`), `resultado` (lo que retorna el protocolo).

**Paso 2 — Mostrar el front end atrapando errores (1 min).**

```bash
python src/main.py examples/error_tipos_incompatibles.mrl
python src/main.py examples/error_asignar_entrada.mrl
```

Resaltar la regla de dominio: *las entradas del paciente son de solo lectura* — el compilador protege los datos clínicos.

**Paso 3 — Compilar y mostrar el LLVM IR (1 min).**

```bash
python src/main.py examples/riesgo_diabetes.mrl
head -40 build/riesgo_diabetes.ll
```

Señalar en el `.ll`: las cadenas globales, los `fcmp`/`icmp` de las condiciones y los saltos condicionales (`br i1`) de cada regla.

**Paso 4 — Ejecutar con un paciente crítico usando la GUI (1 min).**

```bash
python src/gui.py
```

Llenar el formulario en vivo: glucosa `150.5`, HbA1c `9.5`, presión `150`, IMC `32.5`, edad `65`, marcar hipertensión. Al presionar **Evaluar paciente** sale nivel **CRÍTICO** en rojo con 5 recomendaciones. Mencionar que la GUI solo es una capa de presentación: quien decide es el ejecutable nativo generado por LLVM.

**Paso 5 — Ejecutar con un paciente sano (30 s).** En la misma ventana ingresar: `90.0`, `5.2`, `115`, `23.0`, `35`, sin marcar hipertensión. Sale **BAJO** en verde sin recomendaciones — mismo binario, decisión distinta. (Si prefieren mostrar la versión de consola: `./build/riesgo_diabetes`.)

**Paso 6 — Cerrar con la validación automática (30 s).**

```bash
python tests/run_validation.py
```

17/17 pruebas en pantalla como evidencia del plan de validación.


## 7. Estructura del proyecto

```
MediRule/
├── grammar/MediRule.g4        # Gramática ANTLR4 (lexer + parser)
├── src/
│   ├── generated/             # Parser generado por ANTLR (no editar)
│   ├── main.py                # CLI del compilador (medirulec)
│   ├── semantic_analyzer.py   # Análisis semántico (visitor)
│   ├── symbol_table.py        # Tabla de símbolos
│   ├── semantic_error.py      # Formato de errores
│   ├── codegen.py             # Generación de LLVM IR (llvmlite)
│   └── backend.py             # IR → objeto → ejecutable (LLVM + gcc)
│   └── gui.py                 # Interfaz gráfica (Tkinter) sobre el ejecutable
├── examples/                  # 2 protocolos válidos + 5 casos de error
├── tests/run_validation.py    # Plan de validación (17 pruebas)
├── tools/                     # Jar de ANTLR para regenerar el parser
├── build/                     # Salidas de compilación (se crea sola)
└── SETUP.md                   # Este archivo
```