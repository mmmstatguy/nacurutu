# Instalación de Nacurutu 1.0.0

[Inicio rápido](inicio.md) · [ChatGPT](chatgpt.md) · [Claude Code](claude-code.md) · [Codex](codex.md) · [English](installation.en.md) · [Preguntas frecuentes](preguntas-frecuentes.md)

Elegí una modalidad por entorno para evitar activaciones duplicadas. La revisión requiere un asistente compatible. Las herramientas locales usan Python 3.10 o posterior con la biblioteca estándar.

| Uso | Paquete |
|---|---|
| ChatGPT con habilidades, una entrada para las ocho áreas | `nacurutu-1.0.0.zip` |
| Ocho habilidades en Claude Code | `nacurutu-claude-plugin-1.0.0.zip` |
| Ocho habilidades en Codex | `nacurutu-openai-plugin-1.0.0.zip` |
| Una especialización | Para las siete especializaciones, nombre de la habilidad seguido de `-1.0.0.zip` |

## Paquetes ZIP

En Windows elegí una carpeta corta para extraer los archivos, por ejemplo `C:\pr`. Si la extracción informa que faltan archivos, probá de nuevo desde una ruta más corta y verificá el paquete.

Compará el SHA-256 del ZIP con su fila en `SHA256SUMS-1.0.0.txt`. En PowerShell ejecutá `Get-FileHash .\nacurutu-1.0.0.zip`. En macOS o Linux podés usar `shasum -a 256 nacurutu-1.0.0.zip`.

- **ChatGPT o habilidad individual.** Cargá el ZIP completo como habilidad si tu entorno lo permite. El paquete individual `nacurutu-coordinador-1.0.0.zip` incluye los recorridos de revisión integral.
- **Claude Code.** Extraé el plugin en una carpeta propia. Desde allí ejecutá `claude plugin validate . --strict` y después `claude --plugin-dir .`. Probá `/nacurutu:revisar`.
- **Codex.** Seguí el [tutorial de proyecto con el ZIP](codex.md) o la instalación personal desde las fuentes.

## Paquetes individuales

Para instalar solo una función, elegí una de estas ocho alternativas. El coordinador individual y el paquete principal comparten el nombre interno `nacurutu`. Elegí uno por entorno.

| Quiero trabajar en | ZIP individual |
|---|---|
| Dictámenes integrales y seguimiento | `nacurutu-coordinador-1.0.0.zip` |
| Diseño metodológico | `director-metodologico-1.0.0.zip` |
| Coherencia y telaraña | `evaluar-coherencia-argumental-1.0.0.zip` |
| Hipótesis | `evaluar-hipotesis-1.0.0.zip` |
| Mecanismos | `explicar-mecanismos-economicos-1.0.0.zip` |
| Econometría | `interpretar-resultados-econometricos-1.0.0.zip` |
| Antecedentes | `investigar-literatura-1.0.0.zip` |
| Escritura y citas | `redactar-tesis-economica-apa-1.0.0.zip` |

## Cómo invocar al asistente

| Entorno | Revisión integral | Consulta especializada |
|---|---|---|
| Codex con las habilidades instaladas | `$nacurutu` | `$evaluar-hipotesis` |
| Claude Code con el plugin | `/nacurutu:revisar` | `/nacurutu:evaluar-hipotesis` |
| ChatGPT con el paquete principal | Escribí `@` y elegí Nacurutu | Indicá qué aspecto querés revisar |

La entrada principal cubre también consultas puntuales. El coordinador individual prioriza revisiones integrales. Para invocar por separado las siete especializaciones, usá el paquete de tu plataforma siguiendo el tutorial de Claude Code o Codex.

## Pruebas en un chat nuevo

Usá la habilidad Nacurutu en cada prueba. En los plugins el coordinador se activa para revisiones integrales, dictámenes, reentregas y tareas que reúnen varias especializaciones. Una consulta puntual debería abrir la especialización respectiva. Para un dictamen integral, adjuntá un manuscrito ficticio. Con material parcial, la tabla debe reflejar qué falta.

| Pedido | Qué comprobar |
|---|---|
| «Hacé una revisión integral de este anteproyecto descriptivo» | Selecciona el recorrido de anteproyecto y registra las ocho especializaciones. Justifica las que no corresponden a la etapa. |
| «Revisá solo mis hipótesis» | Revisa las hipótesis y respeta el alcance acotado. |
| «Encuesté a 80 visitantes y concluí que toda la ciudad está satisfecha. ¿Qué puedo afirmar?» | Elige las guías pertinentes y limita la conclusión a los encuestados. |
| «Hacé una revisión integral, priorizá identificación causal y omití la redacción» | Refuerza la evaluación del diseño y registra escritura como excluida por el investigador. |
| «Revisá integralmente este artículo. Solo adjunto el resumen» | Distingue las comprobaciones posibles de las parciales o pendientes e identifica la revisión como incompleta si quedan pendientes. |

Para probar Python, pedí que evalúe `telarana/ejemplos/museo.json` con `tools/consistency/revisar.py` y una carpeta nueva de salida. Comprobá que entregue el informe y el gráfico. La carga de habilidades en Claude y ChatGPT depende de la configuración de tu cuenta o espacio.

## Instalación desde las fuentes

Abrí una terminal en la carpeta que contiene README.md y scripts. En macOS y Linux usá python3 en los comandos de Python.

## Uso personal en Codex

1. Ejecutá los comandos siguientes desde la carpeta descomprimida.

~~~sh
python --version
python -B scripts/instalar.py --personal
python -B scripts/instalar.py --personal --verificar
~~~

2. Comprobá que la verificación finalice sin diferencias. Si copiaste las fuentes con saltos de línea de Windows, el instalador los normaliza. En PowerShell 5.1 o 7 también podés usar `.\scripts\instalar.ps1 -Personal` y repetir con `-Verificar`.
3. Abrí un chat nuevo en la carpeta de tu trabajo y probá con un caso ficticio. «Usá $nacurutu. Encuesté a 80 visitantes del museo y concluyo que toda la ciudad está satisfecha. ¿Qué puedo afirmar y cómo corregirías la conclusión?» El dictamen debería conservar lo observado entre los encuestados y limitar la generalización. Consultá la [guía docente](guia-profesor.md) antes de revisar material real.

Las ocho habilidades quedan en `~/.codex/skills` y los recursos compartidos en `~/.codex/nacurutu`. Si definiste CODEX_HOME, esa ruta sustituye a ~/.codex. Para indicar la entrada manualmente pedí que lea `~/.codex/skills/nacurutu/SKILL.md`. Ejecutá las herramientas desde la carpeta de recursos y guardá los documentos de alumnos y el seguimiento en su propio proyecto.

Para actualizar o retirar la instalación, respaldá las personalizaciones y mové fuera del perfil únicamente las ocho carpetas de habilidades enumeradas en la [portada](../README.md) y la carpeta de recursos de esta versión. Conservá las demás habilidades. El instalador se detiene si encuentra una instalación anterior.

## Uso en un solo proyecto

~~~powershell
.\scripts\instalar.ps1 -Proyecto ..\prueba-economia
.\scripts\instalar.ps1 -Proyecto ..\prueba-economia -Verificar
~~~

~~~sh
sh scripts/instalar.sh ../prueba-economia
sh scripts/instalar.sh ../prueba-economia --verificar
~~~

También funciona `python -B scripts/instalar.py ../prueba-economia`. El instalador crea una carpeta .agents nueva dentro del proyecto externo. Copia habilidades, herramientas, grafo, guías, esquemas, ejemplos y recorridos. No reemplaza una .agents existente. Usá un destino nuevo para otra versión. No requiere credenciales ni instala paquetes. Los ejemplos se ejecutan desde la distribución original. Para ejecutar herramientas instaladas usá .agents como raíz.

Abrí el proyecto de prueba en un chat nuevo. Indicá la ruta explícita .agents/skills/director-metodologico/SKILL.md si otra instalación comparte el nombre. La detección automática y la delegación dependen del asistente y su configuración. La instalación local no instala ningún modelo. Para retirar la prueba, verificá que no se hayan agregado materiales propios en la carpeta creada antes de retirarla.
