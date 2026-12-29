# NEXO · Telaraña argumental

El gráfico vincula 15 piezas mediante 19 conexiones. La plantilla de referencia compara presencia en 18 artículos empíricos u ocho descriptivos de referencia, complementada con pautas de tesis. Esta distinción no implica que una descripción sea ajena a la investigación empírica. Las frecuencias no prueban calidad ni equivalen a una nota universitaria.

Desde la raíz, con Python 3.10 o posterior, probá en una ruta nueva.

~~~sh
python -B tools/consistency/revisar.py telarana/ejemplos/museo.json salida-museo
~~~

Abrí salida-museo/telarana.html. Seleccioná una conexión con clic o Tab y Enter. Verde indica coherencia, ámbar una condición, rojo una ruptura y líneas discontinuas ausencias. Mirá también [el ejemplo integrado](visualizacion/museo.html). El ejemplo es un fragmento sintético deliberadamente incompleto. Las omisiones ilustran el gráfico, no justifican calificar una tesis real a partir de un extracto.

## Para un manuscrito real

1. Leé [el protocolo](reglas/libro-de-codigos.md) y [los estados](reglas/reglas-de-estado.md). Fuera de las dos clases cubiertas entregá un análisis cualitativo. Registrá N0 a N14 y E1 a E19, incluso ausencias. Presencia de nodo 0 o 1, con ubicacion si está presente. Conexiones 0, 0.5 o 1. Para las presentes exigí estado y evidencia localizada.
2. Para una ruptura añadí severidad forma o fondo y pasajes como lista de dos citas distintas con ubicación. Una implicancia pendiente de prueba es condicionada. La acumulación R31 requiere dos condicionadas centrales y una ruptura de lectura comprobada. No infieras ausencia de una sección sin leerla.
3. Usá una carpeta privada nueva por versión. El programa guarda la entrada, informe, resultado JSON y HTML. La persona revisora decide la codificación. El programa verifica la estructura, calcula y representa. No interpreta el manuscrito automáticamente.
4. Revisá las conexiones cuestionadas contra el original. El veredicto depende de la codificación. El gráfico de presencia no demuestra que el método sea el mejor. Para localizar tablas y conclusiones dependientes usá el [estado del proyecto](../docs/estado.md).

## Controles de entrega

Después del gráfico, documentá R27, R28 y [R35](reglas/control-causal.md) en el dictamen, por separado. R35 es obligatorio si hay una pretensión causal, aunque falten hipótesis. La herramienta guarda su resultado en control-causal.md, y sin el bloque informa control no registrado. En R27 indicá estado de reproducción, insumos, cálculos y límites. En R28 contrastá población, período, magnitud, signo y robustez en resumen, introducción, resultados y cierre. Estos controles no añaden aristas ni cambian el puntaje. Aplicá R15 a cada corrección propuesta y R22 a cada implicancia del cierre.
