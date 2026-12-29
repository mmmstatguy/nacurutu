# Control de identificación causal (R35)

Juzga si la evidencia permite atribuir un efecto. Es independiente de la coherencia interna, del puntaje y del test eliminatorio. No agrega conexiones ni cambia pesos.

## Cuándo aplicarlo

Es obligatorio si hay una pretensión causal propia del trabajo en la pregunta, los objetivos, las hipótesis, el diseño, la interpretación de resultados, el resumen, las conclusiones o las recomendaciones e implicancias. Alcanza con una. Que figure solo en el resumen o en una recomendación no la excluye. Reconocela por lo que afirma en su contexto («redujo», «gracias al programa», «para bajar X conviene Y») aunque el texto no use la palabra efecto. A la inversa, citar un efecto estimado por otros, discutir un método causal o aclarar que una diferencia no es causal no constituye una pretensión propia. La falta de hipótesis no exime del control. No inventes una hipótesis para poder aplicarlo.

Una descripción no necesita contrafactual. Una comparación antes-después o entre grupos bien medida es válida si se presenta como diferencia observada.

## Qué registrar

Pretensión y lugares revisados, si la pregunta central es causal, si hay hipótesis explícita, parámetro de interés, estrategia, contrafactual, supuestos con su estado, si los datos permiten implementar la estrategia, alcance del cierre, situación de la respuesta central y evidencia localizada. Por cada supuesto por verificar anotá qué falta y cómo comprobarlo.

## Categorías

Recorrelas en este orden y quedate con la primera que se cumpla.

| Categoría | Criterio |
|---|---|
| No aplicable | Revisaste todos los lugares que existen en esta etapa y no hay pretensión causal. Si faltó revisar alguno, corresponde no evaluable. |
| Identificación insuficiente | Hay evidencia de que la estrategia falla: no existe un contrafactual defendible, un supuesto decisivo está incumplido o los datos impiden implementarla. |
| No evaluable | No hay evidencia de falla, pero falta información para juzgar el contrafactual, un supuesto decisivo o los datos. Nombrá qué falta. |
| Identificación condicionada | La estrategia es reconocible y sirve si se cumple una condición nombrada y verificable que todavía no se comprobó. Exige parámetro de interés, supuesto pertinente, qué falta, cómo comprobarlo cuando se pueda y evidencia localizada. Nombrar una técnica o anunciar una intención no alcanza. |
| Identificación defendible | El contrafactual es explícito, cada supuesto decisivo tiene respaldo y los datos permiten la comparación. Admite límites declarados. |

No tener información sobre una estrategia no demuestra que sea insuficiente. Si el material no permite conocerla, corresponde no evaluable. Si muestra que el diseño no puede responder la pretensión causal, corresponde insuficiente. Una limitación declarada tampoco la vuelve suficiente. Las tendencias previas similares respaldan un supuesto, no lo prueban.

Si una codificación no trae este control, informá **control no registrado**. No lo leas como identificación defendible ni como ausencia de pretensiones causales.

## Relación con la telaraña

Un mismo problema lleva un solo número D, aunque aparezca en más de un lugar.

- **E5.** Con hipótesis causal explícita e identificación insuficiente, queda condicionada (R06). No la pases a rota por este único motivo. Sin hipótesis, conservá la ausencia y registrá el problema solo aquí.
- **E6.** Condicionada solo si los datos impiden implementar la estrategia. Un método inadecuado con datos adecuados no la modifica.
- **E18.** Queda condicionada cuando la conclusión central afirma un efecto causal que la estrategia de identificación no permite sostener. Puede permanecer coherente cuando la afirmación causal está respaldada por el diseño o cuando la conclusión reconoce adecuadamente sus limitaciones, siempre que también satisfaga los demás criterios de coherencia. Usar lenguaje causal no la penaliza por sí solo.
- **E16.** Condicionada si una recomendación supone un efecto no identificado.
- **Rota.** Solo con dos afirmaciones incompatibles localizadas. La falta de contrafactual no es una rotura.

## Consecuencia para el dictamen

| Situación | Dictamen mínimo |
|---|---|
| Insuficiente y la pregunta central queda sin respuesta defendible | Cambios mayores, aunque el eliminatorio pase y el cierre sea prudente |
| Insuficiente y tampoco hay una reformulación defendible con los materiales | Replantear |
| Insuficiente, la pregunta central no es causal y su respuesta se conserva al acotar | Cambios menores |
| Condicionada | Según qué respuesta cambia si la condición no se cumple |
| No evaluable | Provisional, con el insumo que falta |
| No aplicable o defendible | Este control no fija un mínimo |

En un anteproyecto, una identificación insuficiente pero corregible llega como máximo a *viable con condiciones*, con problema, corrección, recursos, factibilidad y criterio observable de cumplimiento. Sin alternativa defendible corresponde *no viable con los materiales previstos*. En una reentrega, pasar de causal a descriptiva resuelve la objeción solo si todo el trabajo es coherente con el cambio, desde el título hasta la contribución.

## Registro opcional para la herramienta

El bloque `identificacion_causal` de la codificación sigue este [esquema](../../schemas/identificacion-causal.schema.json). La herramienta de consistencia comprueba sus campos, rechaza los registros incompletos como error de codificación, que no es un juicio sobre el trabajo, asigna la categoría y avisa si E5, E6, E16 o E18 no concuerdan. No lee el manuscrito. Los juicios los aporta la persona revisora.

**Ejemplo.** Un trabajo pregunta si una capacitación aumentó el empleo y compara a los participantes antes y después. No tiene hipótesis y concluye que no puede separar el programa de la recuperación económica. E18 es coherente y R35 es insuficiente. Corresponden cambios mayores: sumar un grupo de comparación o reformular el trabajo completo como descripción de los participantes.

**Comprobación.** El informe distingue coherencia, identificación, severidad, dictamen y cobertura, y ninguna de las cinco se deduce solo de otra.
