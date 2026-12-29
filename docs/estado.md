# Historial privado de la investigación

Guardá las versiones en el proyecto del tesista, nunca dentro de la distribución. Conservá cada original. Desde la raíz del paquete ejecutá los ejemplos de la distribución con Python.

~~~sh
python -B tools/documents/indice.py examples/tesis-descriptiva/manuscrito.txt --buscar "Tabla 1"
python -B tools/context/estado.py examples/tesis-descriptiva/v1.json --contexto C1
python -B tools/context/estado.py examples/tesis-descriptiva/v1.json --nueva examples/tesis-descriptiva/v2.json --salida seguimiento.json
~~~

El índice requiere texto UTF-8 con marcadores de página o saltos de página. Cotejá la página impresa. Un resultado de búsqueda guía la lectura, no certifica ausencia. Tomá la huella de la página de la tabla y registrala en el elemento de evidencia. Reextraé y actualizá las huellas al cambiar el documento. El cotejo no detecta cambios que no se incorporen al estado.

Cada versión sigue el [esquema](../schemas/investigacion.schema.json). Usá identificadores estables, texto, ubicación, tipo, estado y depende como lista de premisas. Ejemplo de recorrido desde C1 por R1 a M1 y D1. Las dependencias de datos deben ser acíclicas. Los vínculos de lectura de la telaraña pueden formar ciclos. El cotejo registra altas, bajas, observaciones previas y cambios en texto, tipo, dependencias o huella. Las conclusiones dependientes vuelven a quedar por verificar. Conservar una decisión aprobada exige comprobar que no hayan cambiado sus premisas.

El archivo de seguimiento contiene el estado revisable en el campo estado. Confirmá cada pendiente antes de usarlo como próxima versión. Una consulta parcial no sustituye una revisión completa. Los campos de afirmaciones, tablas y localizadores requieren carga y verificación humanas o asistidas.


## Navegar por conexiones

El mapa anclas asocia códigos del grafo con identificadores de estado. En el ejemplo, ejecutá python -B tools/context/navegar.py telarana/ejemplos/museo.json examples/tesis-descriptiva/v1.json E7. El programa toma el origen y destino del modelo, devuelve las piezas relacionadas y recorre sus dependencias. Identifica anclas faltantes y rechaza una versión diferente. Registrar las anclas requiere criterio del revisor.
