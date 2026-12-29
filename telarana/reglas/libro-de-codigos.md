# Libro de códigos del grafo argumental

Los identificadores de estudios remiten al corpus de calibración, no incluido. Asigná un identificador propio a cada trabajo para seguir sus evidencias.

## Tipo de trabajo

- **empirico**: la respuesta a la pregunta núcleo es una relación estimada entre variables (un efecto, una elasticidad, una asociación condicional que se interpreta), obtenida con regresión, identificación causal, series de tiempo o un modelo estadístico.
- **descriptivo**: la respuesta es una medición, un indicador, una descomposición, una tipología, una serie o una comparación descriptiva.

**Regla de decisión.** Preguntá qué sostiene la respuesta, no qué herramientas aparecen. Si las regresiones solo sirven para construir la medición (predecir ingresos no observados, descomponer, desestacionalizar, armar un índice, ponderar), el trabajo es **descriptivo**. Si la respuesta es el coeficiente o la relación estimada, es **empírico**.

| Caso | Tipo | Por qué |
|---|---|---|
| Microdescomposiciones (Shapley, Bourguignon-Ferreira-Lustig) | descriptivo | las regresiones arman contrafácticos para descomponer |
| Paneles sintéticos de movilidad | descriptivo | las regresiones predicen ingresos; la respuesta son las transiciones |
| Indicador compuesto de actividad | descriptivo | ARIMA y filtros tratan las series |
| Brechas condicionales por ocupación y elasticidad ingreso-horas que sostienen un mecanismo | empírico (frontera) | la respuesta es la relación estimada |
| Diferencias en diferencias, VI, regresión discontinua | empírico | la respuesta es el efecto |

Si el caso no es claro, elegí el tipo más cercano y registrá `"frontera": true` con una oración que explique la duda.

## Nodos

| ID | Nodo | Se codifica presente si… |
|---|---|---|
| N0 | Núcleo | hay una pregunta u objetivo central identificable |
| N1 | Motivación | se explica por qué el problema importa (económica, social o de política) |
| N2 | Vacío y contribución | se dice qué no sabe la literatura o qué agrega el trabajo |
| N3 | Marco o mecanismo | se presenta una teoría, modelo o argumento causal que organiza las expectativas |
| N4 | Hipótesis o predicciones | se anticipa qué se espera encontrar (explícita o implícitamente) |
| N5 | Datos | se describen fuente, unidad, cobertura y período |
| N6 | Estrategia | se describe el método principal y por qué permite responder |
| N7 | Resultado principal | se informa el hallazgo central con su magnitud |
| N8 | Robustez o validación | se ponen a prueba los resultados ante variantes o amenazas |
| N9 | Heterogeneidad o mecanismo | se exploran diferencias entre grupos o canales del resultado |
| N10 | Contraste con la literatura | se comparan los resultados con trabajos previos |
| N11 | Limitaciones | se reconoce qué no puede concluirse o qué podría sesgar el resultado |
| N12 | Implicancias | se derivan consecuencias para la política, la teoría o un actor |
| N13 | Conclusión | se responde de nuevo la pregunta en el cierre |
| N14 | Preguntas abiertas | se declara qué queda pendiente o se proponen líneas futuras |

Para cada nodo se registra: `presente` (0/1), `explicito` (1 si tiene sección, rótulo o formulación propia; 0 si hay que reconstruirlo) y `ubicacion` (sección o página).

### Umbrales de presencia (v2.2)

La mayor parte del desacuerdo entre codificadores en la v2.1 vino de decidir si un nodo existe, no de las conexiones. Estos umbrales mandan sobre la tabla de arriba:

- **N3, marco o mecanismo.** Presente si **antes de los resultados** el texto presenta una teoría, un modelo o un argumento causal y lo usa para anticipar algo (un signo, un canal, una forma). Un mecanismo que aparece **recién al interpretar** los resultados no es N3: anotalo en `notas` (ver la excepción de E9 y E11). Rótulos descriptivos de un patrón («techo de cristal», «pisos pegajosos») no son un marco.
- **N4, hipótesis o predicciones.** Cuenta cualquier respuesta esperada a la **pregunta núcleo** formulada antes de los resultados: hipótesis propia, «la literatura sugiere…», o la expectativa explícita de los proponentes o del socio del programa. **No** son N4 las predicciones de identificación (efecto nulo en cohortes no expuestas, placebo, signo de la primera etapa): esas son N8.
- **N8, robustez.** Presente si se pone a prueba el resultado ante variantes de especificación, muestra, medición o supuestos, o con pruebas de identificación. **No** es N8 comparar escenarios de política que forman parte de la pregunta (por ejemplo, financiar con deuda o con impuestos, si la pregunta es por los efectos de cada opción).
- **N9, heterogeneidad o mecanismo.** Presente si una desagregación se usa para ver **dónde o por qué** ocurre el resultado (por grupo, cuantil, canal). Si la desagregación es la unidad misma de la pregunta (las regiones cuando la pregunta es por brechas regionales), es el diseño, no N9.

## Secciones

Cada nodo pertenece a una sección habitual. Las conexiones entre nodos de secciones distintas son las que hacen coherente el trabajo, y son las que dibuja la imagen.

| Sección | Nodos |
|---|---|
| Introducción | N0, N1, N2 |
| Marco | N3, N4 |
| Datos y método | N5, N6 |
| Resultados | N7, N8, N9 |
| Discusión | N10, N11, N12 |
| Conclusión | N13, N14 |

Se registra también en qué sección aparece efectivamente cada nodo, porque un artículo puede poner las hipótesis en la introducción o las limitaciones en la conclusión.

## Conexiones

Cada conexión se codifica en tres niveles:

- **1, explícita**: una oración (o dos consecutivas) nombra las dos piezas, o se refiere a ellas sin ambigüedad («la hipótesis», «este resultado», «esta limitación»), y las une con un conector de relación: *para, por lo tanto, en consecuencia, coincide con, en línea con, se debe a, lo que implica, a diferencia de*.
- **0,5, implícita**: las dos piezas existen y la relación se deduce sin dudar, pero ninguna oración la enuncia: solo hay orden, yuxtaposición o repetición de términos.
- **0, ausente**: no se puede reconstruir, o ambas piezas existen pero no se relacionan.

**Prueba operativa.** Si para mostrar la conexión alcanza con citar una oración (o dos seguidas), es 1. Si hay que citar dos pasajes separados y explicar que se relacionan, es 0,5. En la evidencia: para 1, citá la oración; para 0,5, indicá las dos ubicaciones.

El patrón de referencia usa la presencia (explícita o implícita), porque refleja la lógica del argumento con independencia del formato de revista.

| ID | De → a | Significado |
|---|---|---|
| E1 | N1 → N0 | la motivación justifica la pregunta |
| E2 | N2 → N0 | el vacío delimita la pregunta |
| E3 | N3 → N4 | el marco genera las hipótesis o predicciones |
| E4 | N0 → N4 | las hipótesis se formulan como respuesta tentativa a la pregunta |
| E5 | N4 → N6 | el método se elige para contrastar las hipótesis o responder la pregunta |
| E6 | N5 → N6 | los datos permiten aplicar el método (unidad, variación, cobertura) |
| E7 | N6 → N7 | el resultado se presenta como producto del método |
| E8 | N7 → N4 | el resultado se evalúa contra la hipótesis o la pregunta |
| E9 | N7 → N3 | el resultado se interpreta con el marco o el mecanismo |
| E10 | N8 → N7 | la robustez sostiene o acota el resultado principal |
| E11 | N9 → N3 | la heterogeneidad o los canales se vinculan con el mecanismo |
| E12 | N7 → N10 | el resultado se compara con la literatura |
| E13 | N10 → N2 | la discusión retoma la contribución declarada |
| E14 | N6 → N11 | las limitaciones se derivan del método o los datos |
| E15 | N11 → N13 | las limitaciones condicionan la conclusión |
| E16 | N7 → N12 | las implicancias se derivan del resultado |
| E17 | N11 → N12 | las implicancias se acotan por las limitaciones |
| E18 | N13 → N0 | la conclusión responde la pregunta núcleo |
| E19 | N13 → N14 | el cierre declara lo que queda abierto |

### Aclaraciones por conexión

- **E1.** Vale 1 solo si una oración (o dos seguidas) une la motivación con la **pregunta u objetivo** («por eso este trabajo pregunta…», «dada esta importancia, el objetivo es…»). Si la oración une la motivación con el vacío («pese a su importancia, hay poca evidencia»), E1 es 0,5 y esa oración cuenta para E2. Un rasgo del diseño del programa («dado que la AUH es nacional, se pregunta si redujo las brechas») no es motivación: es la razón de la pregunta, y E1 se busca en otra parte.

  - 0,5: la importancia del tema está en el primer párrafo y el objetivo en el último, sin oración que los una .

- **Dónde buscar N4.** Buscá expectativas en todo el texto anterior a los resultados, incluidos el marco, la estrategia y la descripción de los datos («se espera que…», «debería observarse…»), no solo en la introducción.
- **N4 y E4.** N4 está presente si el texto anticipa una respuesta esperada **antes** de los resultados (hipótesis rotulada, «esperamos que…», «la literatura sugiere que…»). Un adelanto de resultados en la introducción no es una hipótesis. Si no hay ninguna anticipación, N4 = 0 y E4 = 0.
- **Hipótesis metodológica.** Si la hipótesis afirma que el método permitirá medir o estimar algo («el indicador permitirá medir…», «los paneles sintéticos permitirán estimar…»), registrá `"hipotesis_metodologica": true`. E4 se codifica igual; en una tesis, E4 es *coherente* solo si la pregunta núcleo también es sobre la factibilidad del método, y *condicionada* si la pregunta es sustantiva.
- **E3.** Vale 1 solo si la hipótesis se presenta como consecuencia del marco (con conector). Si el apoyo viene de antecedentes empíricos y no del marco conceptual, es 0,5.
- **E9 y E11 sin N3.** Si N3 = 0 pero la discusión interpreta el resultado o la heterogeneidad con un mecanismo **enunciado** («lo que sugiere que reducir la distancia a la escuela fue el efecto principal»), E9 o E11 valen 0,5 y no 0. Es la única excepción a «las conexiones de un nodo ausente valen 0».
- **E15.** Mira el **cierre** (conclusión o discusión final). 1 si el cierre acota la conclusión por una limitación. 0,5 si la limitación acota «nuestros resultados» en otra sección (datos, estrategia, discusión) y el cierre no la retoma. 0 si nada acota la conclusión.
- **E19.** Mira el **cierre**. 1 si declara qué queda abierto. 0,5 si la agenda está en otra parte (introducción, discusión) y el cierre solo alude al problema pendiente («a puzzlingly large gap remains»). 0 si no hay agenda.
- **E13.** 1 si la discusión o la conclusión sitúan el aporte frente al vacío o la literatura («contribuye», «a diferencia de», «primer estudio para…»). 0,5 si solo repiten la novedad del producto sin relacionarla con el vacío. 0 si no vuelven a la contribución.
- **E17.** 1 si una oración restringe una implicancia por una limitación («dado que no es causal, la recomendación debe tomarse con cautela»). 0,5 si una cautela general del cierre alcanza a todas las conclusiones, implicancias incluidas, sin nombrarlas. 0 si las implicancias se afirman sin matiz. Una recomendación que **sale de** una limitación (por ejemplo, «faltan datos, por lo tanto se recomienda producirlos») no es E17: anotala en `notas`.

Para cada conexión se registra `presente` (0, 0,5 o 1) y `evidencia` (cita breve de menos de 15 palabras o paráfrasis, con ubicación).

## Formato de salida por trabajo (JSON)

```json
{
  "id": "ejemplo-01",
  "referencia": "Autor (año). Título. Revista, vol(n), pp.",
  "url": "...",
  "tipo": "empirico | descriptivo",
  "frontera": false,
  "hipotesis_metodologica": false,
  "nodos": {"N0": {"presente": 1, "explicito": 1, "ubicacion": "§1"}, "...": {}},
  "conexiones": {"E1": {"presente": 1, "estado": "coherente", "evidencia": "§1, motivación y objetivo"}, "...": {}},
  "notas": "dudas de codificación"
}
```

## Reglas

- Codificá lo que el texto dice, no lo que debería decir.
- Ante la duda entre 0 y 1, codificá 0 y explicá la duda en `notas`.
- Las conexiones de un nodo ausente valen 0 (salvo la excepción de E9 y E11).
- Diferencia de género: los artículos suelen dejar implícitas las hipótesis y el marco. Por eso se registra `explicito` aparte, y la comparación con una tesis usa la presencia, no la explicitud, salvo que la norma de tesis exija explicitarlas.

## Codificación de una tesis

Una tesis se codifica con los mismos nodos y conexiones, y cada conexión presente lleva además un `estado`:

- `coherente`: el vínculo existe y lo que dice una sección es consistente con la otra;
- `condicionada`: el vínculo existe, pero vale con una condición que la tesis no declara del todo (alcance exploratorio, supuesto no verificado);
- Rota exige dos pasajes incompatibles localizados. El exceso de alcance por sí solo queda condicionado.

El bloque opcional `identificacion_causal` registra R35 fuera de los nodos y las conexiones. Seguí el [control causal](control-causal.md). Los archivos que no lo traen siguen siendo válidos y se informan como control no registrado.

Reglas para el estado:

- Toda conexión `rota` lleva `"severidad"`: **`fondo`** solo si, corregida, cambia **el signo, la significación estadística o la respuesta a la pregunta núcleo**, o invalida la muestra o el dato en que se apoya la conclusión (por ejemplo, una tasa implícita incompatible con la que se afirma; el signo de un determinante tomado de la columna equivocada). **`forma`** en los demás casos: rótulos, períodos, números de tabla, redacción, una magnitud mal calculada que conserva la dirección (12 % en vez de 14 %), o un error en una predicción o síntesis intermedia que no cambia la respuesta. Si con el texto no se puede saber, `fondo`, y explicalo.

- Para codificar `rota` hay que citar **los dos pasajes** (o el pasaje y la cifra del cuadro) que no pueden ser ciertos a la vez. Si no se pueden citar, es `condicionada`.
- Si una parte de la conexión está rota y otra no, el estado es `rota` y la evidencia dice cuál parte.
- **Recalcular cifras.** Si el texto afirma una coincidencia entre cifras (con un dato externo, con otra tabla o con el resumen), recalculá con los cuadros del propio trabajo antes de aceptarla. Por ejemplo, sumar las celdas de una matriz de transición para obtener la tasa implícita de cada año.

Una conexión ausente se compara con la referencia: si es *esencial* para ese tipo de trabajo, se dibuja como faltante.

## Clases del grafo de referencia

Con los artículos de cada tipo se calcula la proporción en que aparece cada nodo y cada conexión:

- *esencial*: 80 % o más;
- *habitual*: de 50 % a 79 %;
- *opcional*: menos de 50 %.

## Del patrón de revista al formato de tesis

Los artículos usan un formato compacto: la pregunta y las hipótesis suelen ir en la introducción, el marco puede ser un párrafo y la discusión puede estar dentro de los resultados o de la conclusión. Una tesis tiene más secciones y la norma exige explicitar cada pieza. La comparación se hace en dos capas:

1. **Lógica del argumento**: la tesis tiene que tener, explícitas o implícitas, las conexiones que el patrón marca como esenciales o habituales para su tipo de trabajo.
2. **Formato de tesis**: toda conexión que el patrón marca como esencial o habitual tiene que estar explícita en la tesis y en su sección propia (introducción: N0–N2; marco: N3–N4; datos y método: N5–N6; resultados: N7–N9; discusión: N10–N12; conclusión: N13–N14). Lo que en un artículo se da a entender, en una tesis se escribe.
