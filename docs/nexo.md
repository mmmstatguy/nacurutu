# Cómo leer la telaraña NEXO

[Inicio rápido](inicio.md) · [Caso del museo](caso-museo.md) · [Procedimiento técnico](../telarana/README.md)

Empezá por una pregunta concreta. **¿El resultado principal sale del método que describe el trabajo?** En el gráfico, elegí E7 para comparar esas dos piezas. Después elegí E18 para comprobar si la conclusión responde a la pregunta original.

![Ejemplo del museo con las conexiones entre los componentes de la investigación](../assets/telarana-ejemplo.png)

Para explorar el gráfico, descargá las fuentes, abrí [museo.html](../telarana/visualizacion/museo.html) localmente en un navegador y elegí una línea con el mouse o con Tab y Enter. En GitHub, la vista del archivo HTML puede mostrar el código. La imagen anterior es una captura estática.

| Señal | Qué indica | Qué revisar |
|---|---|---|
| Verde | Conexión coherente | Confirmá los pasajes y conservá el vínculo. |
| Ámbar | Conexión condicionada | Explicitá el supuesto o acotá la afirmación. |
| Rojo | Ruptura | Cotejá los pasajes incompatibles y corregí el que carece de apoyo. |
| Línea discontinua | Conexión ausente | Comprobá si corresponde al diseño y si tenés el texto completo. |

## Qué representan los 15 nodos

| Etapa | Piezas que buscás en el manuscrito |
|---|---|
| Planteamiento | N0 pregunta central, N1 motivación, N2 vacío y contribución |
| Explicación | N3 marco o mecanismo, N4 hipótesis o predicciones |
| Evidencia | N5 datos, N6 estrategia, N7 resultado principal |
| Evaluación | N8 robustez o validación, N9 heterogeneidad o mecanismo, N10 contraste con la literatura |
| Cierre | N11 limitaciones, N12 implicancias, N13 conclusión, N14 preguntas abiertas |

## Qué revisar en las 19 conexiones

| Enlace | Pregunta de control |
|---|---|
| E1 · N1 → N0 | ¿La motivación justifica la pregunta? |
| E2 · N2 → N0 | ¿El vacío delimita lo que se investiga? |
| E3 · N3 → N4 | ¿La teoría permite derivar la predicción? |
| E4 · N0 → N4 | ¿La hipótesis guarda relación con la pregunta? |
| E5 · N4 → N6 | ¿La estrategia permite contrastarla? |
| E6 · N5 → N6 | ¿Los datos permiten aplicar el método? |
| E7 · N6 → N7 | ¿El método produce el resultado comunicado? |
| E8 · N7 → N4 | ¿Se confronta el resultado con la predicción? |
| E9 · N7 → N3 | ¿Se interpreta el resultado a la luz del marco? |
| E10 · N8 → N7 | ¿La validación examina el resultado central? |
| E11 · N9 → N3 | ¿Los patrones por grupo ayudan a evaluar el mecanismo? |
| E12 · N7 → N10 | ¿Se compara el hallazgo con estudios pertinentes? |
| E13 · N10 → N2 | ¿La comparación aclara qué aporta el trabajo? |
| E14 · N6 → N11 | ¿Se explican las restricciones del diseño? |
| E15 · N11 → N13 | ¿Esas restricciones acotan la conclusión? |
| E16 · N7 → N12 | ¿Los resultados respaldan las recomendaciones? |
| E17 · N11 → N12 | ¿Las recomendaciones respetan los límites? |
| E18 · N13 → N0 | ¿El cierre responde a la pregunta inicial? |
| E19 · N13 → N14 | ¿Del cierre surgen nuevas preguntas justificadas? |

## Cómo interpretar el resultado

En el ejemplo descriptivo del museo, el motor da **56/100**. La estructura obtiene **47/100** porque faltan piezas del trabajo completo. La coherencia obtiene **73/100**. El motor pondera reglas aplicables para calcular el resultado global. Promediar ambas cifras daría un valor incorrecto.

El **eliminatorio** controla requisitos críticos del argumento. Si falla, mirá primero qué vínculo se rompió, aunque el puntaje sea alto. El museo pasa ese control y queda clasificado como incompleto. El ejemplo es un fragmento didáctico. Las cifras orientan la revisión y el docente decide la calificación.

## Cómo obtener tu gráfico

1. Pedí la [revisión de coherencia](prompts.md#8-coherencia-argumental-y-nexo) y comprobá que el diseño admita el modelo descriptivo o empírico. En otros diseños pedí una lectura cualitativa.
2. Revisá los pasajes usados para codificar nodos y conexiones. El motor recibe un JSON codificado. La lectura y la selección de evidencia corresponden a quien revisa.
3. Si se ejecutó el motor, conservá juntos `entrada.json`, `resultado.json`, `informe.md`, `control-causal.md` y `telarana.html`. Abrí el HTML en tu navegador. Si la herramienta no puede ejecutar Python, dejá el puntaje pendiente.

Para reproducir el ejemplo desde la carpeta de fuentes con Python 3.10 o posterior, usá una carpeta de salida nueva. En macOS o Linux usá `python3`.

~~~sh
python -B tools/consistency/revisar.py telarana/ejemplos/museo.json salida-museo
~~~

Para codificar otra investigación, seguí el [libro de códigos](../telarana/reglas/libro-de-codigos.md) y las [reglas de estado](../telarana/reglas/reglas-de-estado.md).
