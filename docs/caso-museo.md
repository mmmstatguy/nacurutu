# De la primera entrega a la corrección · Museo municipal

[Inicio rápido](inicio.md) · [Guía visual de NEXO](nexo.md)

Este caso ficticio se puede seguir a mano. Las devoluciones de ejemplo muestran qué comprobar. Los puntajes de la primera versión provienen de la ejecución del motor sobre el ejemplo incluido.

## 1. Primera entrega

> **§1.** ¿Cambió la participación local en junio?  
> **§2.** Se comparan los cortes de junio en un museo.  
> **Tabla 1.** En 2019 hubo 30 visitantes locales de 100. En 2024 hubo 39 de 100.  
> **§3.** Aumento de nueve puntos.  
> **§4.** La fracción local aumentó entre los dos cortes de junio.

Podés copiar el fragmento o adjuntar el [manuscrito](../examples/tesis-descriptiva/manuscrito.txt) y la [tabla original](../examples/tesis-descriptiva/datos.csv).

## 2. Pedido

> Usá expresamente este ejemplo del museo. Verificá el cálculo, el alcance de la conclusión y qué falta para tratarlo como tesis completa. Señalá las prioridades para la segunda entrega.

## 3. Dictamen de ejemplo

**Revisión parcial.** El cambio de 30/100 a 39/100 equivale a **9 puntos porcentuales**. La dirección y la magnitud son correctas. Conviene precisar la unidad en §3 y mantener la comparación limitada a los dos meses de junio. Los cortes no permiten seguir a las mismas personas ni atribuir el cambio a una política.

| Área | Qué permite comprobar el fragmento |
|---|---|
| Coordinación | Hay pregunta, método, resultado y cierre. Falta el resto del manuscrito. |
| Método | Ambos cortes usan el mismo mes y denominador. Falta saber cómo se registró la residencia. |
| Literatura | Pendiente de antecedentes y fuentes. |
| Hipótesis | La pregunta descriptiva se puede responder con la comparación. |
| Econometría | Se verifica la diferencia de proporciones. El fragmento no estima un modelo. |
| Mecanismos | Para explicar el cambio haría falta evidencia adicional. |
| Redacción | Especificar «puntos porcentuales» y los años. |
| Coherencia | E6, E7 y E18 permiten seguir los datos, la estimación y el cierre. |

## 4. Gráfico de la primera entrega

Abrí el [gráfico del museo](../telarana/visualizacion/museo.html) localmente. En E7 comprobá la resta 39 − 30. En E18 observá que el cierre se limita a junio. La [codificación original](../telarana/ejemplos/museo.json) devuelve 56/100 global, 47 en estructura y 73 en coherencia. Pasa el eliminatorio y queda incompleta. [Cómo reproducirlo](nexo.md#cómo-obtener-tu-gráfico)

## 5. Reentrega con un dato corregido

Para ensayar una rectificación, el [estado de la segunda versión](../examples/tesis-descriptiva/v2.json) sustituye 39 % por 34 % en la evidencia D1 y conserva el resultado anterior R1. La [primera versión](../examples/tesis-descriptiva/v1.json) y el CSV original conservan 39 %. En una revisión real habría que aclarar qué fuente respalda la rectificación.

> Compará las dos versiones del ejemplo. Suponé que confirmé el 34 % de 2024. ¿Qué afirmación quedó desactualizada? ¿Se mantiene la conclusión? Mostrá las correcciones pendientes.

**Devolución esperada.** La diferencia es ahora 34 − 30 = **4 puntos porcentuales**. El aumento de nueve puntos quedó desactualizado. La dirección del cambio se conserva. Hay que corregir §3 y revisar cualquier resumen, tabla o gráfico que repita la cifra anterior.

## 6. Texto listo para volver a revisar

> En el museo estudiado, la proporción de visitantes locales pasó del 30 % en junio de 2019 al 34 % en junio de 2024, un aumento de cuatro puntos porcentuales.

Antes de cerrar, archivá la fuente corregida y actualizá la evidencia de E7. El gráfico anterior pertenece a la primera versión. Para puntuar la segunda hay que actualizar la codificación y ejecutar el motor de nuevo. [Seguimiento de versiones](estado.md)
