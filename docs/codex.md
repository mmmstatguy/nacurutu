# Usar Nacurutu en Codex

[Inicio rápido](inicio.md) · [Instalación personal desde las fuentes](instalacion.md#uso-personal-en-codex)

Esta opción usa las ocho habilidades incluidas en el paquete OpenAI. Funciona en un proyecto local de Codex que admita habilidades de proyecto. Para probarla, elegí una carpeta nueva.

1. Descargá y extraé **nacurutu-openai-plugin-1.0.0.zip** en una ruta corta. Ubicá la carpeta `skills` del paquete.
2. Creá una carpeta de prueba, por ejemplo `prueba-economia`. Dentro de ella creá la carpeta `.agents`.
3. Copiá la carpeta completa `skills` dentro de `.agents`. Conservá todas las subcarpetas y recursos. Si ya existe una carpeta `.agents/skills`, hacé la prueba en otro proyecto para evitar sobrescrituras.
4. Verificá la estructura. Entre las ocho entradas tienen que estar estas dos.

~~~text
prueba-economia/
  .agents/
    skills/
      nacurutu/
        SKILL.md
      evaluar-hipotesis/
        SKILL.md
~~~

5. Abrí `prueba-economia` en Codex e iniciá un chat nuevo. En la CLI o extensión escribí `/skills` o `$` para ver las habilidades. Seleccioná `$nacurutu` y pegá el [pedido de prueba](inicio.md#2-probá-con-dos-frases).

Para una revisión específica, probá lo siguiente dentro del chat de Codex.

> $evaluar-hipotesis ¿Qué observación refutaría esta hipótesis? «Una reducción en el tiempo de viaje aumenta la asistencia a clases».

**Si falta Nacurutu**, revisá que el proyecto abierto sea el correcto y que la ruta termine en `.agents/skills/nacurutu/SKILL.md`. Un nivel duplicado como `skills/skills` impide encontrar la entrada esperada. Evitá habilitar a la vez el plugin y esta copia de proyecto. [Guía oficial de habilidades de Codex](https://developers.openai.com/codex/skills)

Esta instalación carga las habilidades del paquete. Para usar el instalador de Python con recursos compartidos, seguí la [instalación desde las fuentes](instalacion.md#instalación-desde-las-fuentes).
