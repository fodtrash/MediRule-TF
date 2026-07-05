# 🩺 MediRule

## 💡 Motivación

Los protocolos de control de diabetes (guías ADA / ALAD) son lógica de decisión estructurada: umbrales de glucosa, HbA1c, presión arterial e IMC que determinan el nivel de riesgo de un paciente y las acciones a tomar. Hoy, digitalizar un protocolo implica traducirlo a un lenguaje de propósito general, donde la lógica clínica queda enterrada entre detalles técnicos y deja de ser auditable por quien la diseñó.

MediRule permite expresar el protocolo directamente, con una sintaxis que refleja su estructura natural, y **compilarlo a un ejecutable nativo** que el personal de salud de primer nivel usa ingresando los indicadores del paciente.

| Aspecto | Con lenguajes tradicionales | Con MediRule |
|---|---|---|
| Legibilidad | Lógica clínica enterrada en código | Reglas `si ... entonces` explícitas |
| Auditoría | Solo el programador entiende el código | El especialista puede leer el protocolo |
| Seguridad | Nada impide modificar datos del paciente | Las `entradas` son de solo lectura por diseño |
| Distribución | Requiere entorno de ejecución | Ejecutable nativo autónomo |

## 🧠 ¿Qué es MediRule?

Cada protocolo se define en cuatro secciones:

```
┌────────────────────────────────────────────────┐
│           protocolo RiesgoDiabetes             │
├────────────┬───────────────────────────────────┤
│ entradas   │ Datos clínicos del paciente (RO)  │
├────────────┼───────────────────────────────────┤
│ variables  │ Estado interno del protocolo      │
├────────────┼───────────────────────────────────┤
│ reglas     │ Decisiones: si <cond> entonces {} │
├────────────┼───────────────────────────────────┤
│ resultado  │ Valor que retorna la evaluación   │
└────────────┴───────────────────────────────────┘
```

```
protocolo RiesgoDiabetes {
    entradas {
        glucosa_ayunas : decimal;   // mg/dL
        hba1c          : decimal;   // %
    }
    variables {
        puntaje : entero = 0;
        nivel   : texto = "BAJO";
    }
    reglas {
        si glucosa_ayunas >= 126.0 y hba1c >= 6.5 entonces {
            asignar puntaje = puntaje + 3;
            recomendar "Confirmar diagnostico con segunda prueba";
        }
    }
    resultado {
        si puntaje >= 3 entonces { asignar nivel = "ALTO"; }
        retornar nivel;
    }
}
```

## 🏗 Arquitectura del compilador

```
Código fuente (.mrl)
       │
       ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│  Lexer       │──▶│  Parser      │──▶│  Análisis    │
│  (ANTLR4)    │   │  (ANTLR4)    │   │  Semántico   │
└──────────────┘   └──────────────┘   └──────┬───────┘
                                             │
        ┌────────────────────────────────────┘
        ▼
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│ Generación   │──▶│ Optimización │──▶│ Objeto +     │
│ LLVM IR      │   │ LLVM (O2)    │   │ enlace (gcc) │
│ (llvmlite)   │   └──────────────┘   └──────┬───────┘
└──────────────┘                             ▼
                                        Ejecutable
```

- **Front end:** gramática en `grammar/MediRule.g4`; análisis semántico con visitor y tabla de símbolos en `src/`.
- **Back end:** `src/codegen.py` emite LLVM IR (condiciones → `icmp`/`fcmp` + `br`, reglas → bloques básicos); `src/backend.py` optimiza con los passes de LLVM y enlaza el ejecutable.

## ✨ Características del lenguaje

| Tipo | Descripción | Uso clínico típico |
|------|-------------|--------------------|
| `entero` | Enteros (i32) | Edad, presión sistólica, puntajes |
| `decimal` | Punto flotante (double) | Glucosa, HbA1c, IMC, dosis |
| `texto` | Cadenas | Niveles de riesgo, mensajes |
| `logico` | Booleanos (i1) | Antecedentes: hipertensión, diagnóstico previo |

- Condiciones compuestas con `y`, `o`, `no` y paréntesis, con precedencia formal.
- Aritmética `+ - * /` con promoción implícita `entero → decimal` (nunca al revés: no se pierde precisión clínica).
- `recomendar` acumula indicaciones; `retornar` define el resultado del protocolo.
- **Entradas de solo lectura:** el compilador rechaza cualquier asignación a datos del paciente.

## 🔍 Validaciones semánticas

| Validación | Tipo |
|---|---|
| Declaración duplicada (entradas y variables comparten espacio de nombres) | ❌ Error |
| Variable no declarada en reglas o expresiones | ❌ Error |
| Asignación a una entrada del paciente (solo lectura) | ❌ Error |
| Tipos incompatibles en asignación (incluye narrowing decimal → entero) | ❌ Error |
| Tipos incompatibles en comparación | ❌ Error |
| Entradas de tipo `texto` (los datos del paciente deben ser medibles) | ❌ Error |
| Símbolo declarado que nunca se usa | ⚠️ Advertencia |

## ⚙ Instalación y uso

Ver **[SETUP.md](SETUP.md)** para la guía completa (instalación, demo y solución de problemas). Versión corta:

```bash
pip install -r requirements.txt
python src/main.py examples/riesgo_diabetes.mrl   # compilar
./build/riesgo_diabetes                            # ejecutar (consola)
python src/gui.py                                  # ejecutar (interfaz gráfica)
python tests/run_validation.py                     # plan de validación (17 pruebas)
```

## 🖥 Interfaz gráfica

`src/gui.py` (Tkinter, sin dependencias extra) hace el protocolo accesible sin consola: parsea el `.mrl` con el mismo front end del compilador, genera el formulario automáticamente a partir de las `entradas` declaradas, compila el binario si hace falta y lo ejecuta por detrás. El nivel de riesgo se muestra con color según severidad y las recomendaciones en lista. La GUI es solo presentación: toda la lógica clínica vive en el ejecutable nativo generado por LLVM.

## 🧪 Plan de validación

`tests/run_validation.py` corre tres niveles: (1) el front end rechaza los 5 programas inválidos con el mensaje correcto, (2) los programas válidos compilan hasta ejecutable, y (3) el ejecutable produce los niveles de riesgo y recomendaciones esperados para casos clínicos de referencia (crítico, sano, prediabetes, moderado, hiper/hipoglucemia).
