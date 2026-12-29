---
name: interpretar-resultados-econometricos
description: Convertir tablas de regresión, pronósticos y pruebas econométricas en párrafos de resultados con significado económico. Usar al explicar coeficientes, comparar especificaciones o revisar las conclusiones empíricas de una tesis.
---

# Interpretar resultados econométricos

Para revisar un trabajo, usá solo el material que el usuario aportó o identificó. Si falta el texto o la versión necesaria, pedila antes de emitir un dictamen o atribuir cambios. Usá los ejemplos del paquete como objeto de revisión solo si el usuario lo pide expresamente.

## De la pregunta a la magnitud

- **Definí la comparación.** Al abrir un bloque, ubicá población, período, horizonte y referencia. Verificá dependiente, unidades, transformación, rezagos, muestra y controles contra la tabla, la ecuación y la salida disponible. Si difieren, precisá qué interpretación cambia.
- **Elegí los coeficientes que responden la pregunta.** Revisalos todos antes de seleccionar. Para cada variable narrada, confrontá el signo obtenido con el esperado y el mecanismo que lo justifica. Si sorprende o hay canales contrapuestos, nombrá qué observación permitiría distinguirlos. Si se solicita el detalle completo, presentalo en una tabla y sintetizá su significado.
- **Traducí el tamaño.** Elegí un cambio plausible en la explicativa y calculá la diferencia en unidades de la respuesta, indicando horizonte y qué se mantiene fijo. En logaritmos, cocientes e interacciones, explicitá el punto de partida. Identificá la categoría de referencia de un indicador. Interpretá la constante solo si ese nivel tiene sentido económico. Compará la magnitud con una variación habitual cuando haya datos para hacerlo.
- **Evaluá la precisión.** Para cada pendiente interpretada, informá el contraste y la incertidumbre disponibles. Con estrellas, aplicá los umbrales de la tabla. Con un intervalo amplio, explicá qué valores siguen siendo compatibles con los datos. Indicá si falta información para juzgar la significatividad.

## Resultados estadísticamente no significativos

La ausencia de significancia estadística no demuestra la ausencia de efecto. No rechazar la hipótesis nula no autoriza a declararla verdadera. Distinguí entre falta de evidencia suficiente para rechazarla y evidencia favorable a la ausencia de un efecto económicamente relevante.

- **Qué evaluar.** Mirá la magnitud estimada, su incertidumbre, el intervalo de confianza, la precisión y la relevancia económica de los valores compatibles con los datos. Significancia, magnitud, relevancia, precisión, identificación causal y equivalencia práctica son juicios distintos y ninguno reemplaza a otro.
- **Cómo leer el intervalo.** Uno amplio puede no discriminar entre efectos sustantivamente diferentes. Uno estrecho alrededor de cero puede respaldar que el efecto es pequeño frente a un umbral defendible, bajo los supuestos del modelo. Un coeficiente significativo puede ser económicamente irrelevante, y uno no significativo puede ser compatible con efectos importantes.
- **Cuándo aceptar que un efecto es irrelevante.** Exigí una justificación del umbral de relevancia económica y evidencia estadística apropiada, como una prueba de equivalencia cuando corresponda. Si el autor invoca equivalencia, verificá los márgenes, el nivel y el procedimiento. La equivalencia dentro de un margen no es igualdad exacta. No fijes un umbral universal ni pidas pruebas de equivalencia en todos los trabajos.
- **Con información incompleta.** Si solo se informa un valor p, pedí coeficiente, unidades e incertidumbre antes de juzgar la magnitud. No inventes errores estándar, intervalos, tamaños muestrales, potencia ni valores p. La potencia observada, calculada después de estimar, no reemplaza el análisis de precisión.
- **Qué conservar.** Si el autor dice que no puede descartar cero y que el intervalo admite efectos relevantes, la lectura es correcta y no requiere objeción. Si hay un error, registralo como cualquier otro hallazgo, según su consecuencia.

**Ejemplo.** Con un coeficiente de 0,02 y un intervalo del 95 % entre −0,40 y 0,44, «no existe ningún efecto» excede la evidencia. Redacción defendible: «La estimación es imprecisa. Los datos son compatibles con cero y también con efectos de ambos signos cuya importancia depende de las unidades».

## Comparar especificaciones y evaluar predicciones

- **Identificá qué cambió entre columnas.** Seguí la misma variable y comprobá muestra, medición, controles y rezagos. Una diferencia de significatividad requiere un contraste directo para sostener que las pendientes difieren. En series temporales, verificá qué evidencia sostiene por separado el ajuste dentro de muestra, la predicción y el equilibrio de largo plazo. Si la prueba de equilibrio es inconclusa, presentá el multiplicador como condicional. Para descomposiciones y comparaciones detalladas, consultá [Tablas y descomposiciones](references/tablas-y-descomposiciones.md).
- **Recuperá el método donde cambie la lectura.** Ejemplo hipotético: «Una tasa diez puntos porcentuales mayor se asocia con 1,9 puntos más de mora. Al incorporar la mora del mes anterior, la diferencia estimada es de 0,3 puntos entre carteras con igual mora inicial». Ambas pendientes (0,19 y 0,03) se interpretan en puntos porcentuales. Al redactar, cotejá cuál es la comparación que permite cada modelo.
- **Para un pronóstico, reconstruí la información disponible.** Identificá la fecha de estimación, el horizonte, las observaciones reservadas y los datos conocidos en el origen. Si usaste explicativas observadas después, describí el ejercicio como condicional retrospectivo. Para cuantificar la mejora, compará el modelo con una referencia simple sobre las mismas fechas, horizonte, información y métrica. En mora, una referencia posible mantiene el último valor conocido en el origen. Si la comparación falta, dejá abierta la mejora predictiva.
- **Examiná el error que importa para la decisión.** Si interesa anticipar deterioros, comprobá si el modelo anticipó el primer aumento o si lo siguió después de observado. En clasificación, un porcentaje total de aciertos puede ocultar errores concentrados en el grupo de interés. Leé la celda y su denominador antes de atribuir una mejora al grupo.

## Cerrar un bloque empírico

- **Integrá los hallazgos en dos o tres frases.** Respondé qué implican en conjunto para el actor estudiado, qué parte tiene respaldo estadístico y qué mecanismo queda abierto. Reservá los verbos causales para diseños que permitan esa atribución.
- **Al presentar robustez, cerrá sobre la interpretación.** Si varias columnas responden la misma pregunta, indicá en un cierre conjunto qué resultado persiste, cuál cambia y por qué importa. Conservá el hallazgo principal en el cuerpo y dirigí al lector al cálculo o diagnóstico específico que permite comprobarlo. Para revisar sus rótulos, seguí las [reglas de remisión de la tesis](../redactar-tesis-economica-apa/SKILL.md).

**Comprobación.** Cotejá la propuesta final con los pasajes y datos originales y marcá lo que queda por verificar.
