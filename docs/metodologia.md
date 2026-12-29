# Evaluar una elección metodológica

Separá enfoque, objetivo, diseño y datos. Una medición descriptiva puede ser cuantitativa. El estimando es la cantidad de interés que el análisis quiere recuperar. En trabajos formales o interpretativos especificá la proposición y qué razonamiento o fuente la sustenta.

1. Describí el contraste mínimo antes de juzgar la técnica. Para causalidad definí el contrafactual y separá la estrategia que falla de la que todavía no se puede evaluar. Para pronóstico fijá fecha de origen, horizonte y pérdida. Para estudios documentales explicitá cómo tratarás el sesgo de selección.
2. Comprobá acceso y cobertura. Ejemplo con datos sintéticos de la distribución, `python -B tools/statistics/perfil.py --csv examples/tesis-descriptiva/datos.csv --clave anio mes`. El recálculo `python -B tools/statistics/perfil.py --cambio 250 280` informa aumento relativo, no puntos porcentuales.
3. Compará el diseño más sencillo que podría responder con la alternativa más convincente. Indicá el dato que cambiaría la elección y un diagnóstico realizable. Conservar un diseño descriptivo puede ser la decisión correcta.
4. Revisá en originales el uso del método en trabajos comparables. Cotejá población, variación, modelo, supuesto y localizador. Identificá qué no se transfiere.
5. Emití un dictamen por pregunta y precisá la función de cada técnica. Si ninguna identifica el efecto pedido, documentá la mejor respuesta con alcance restringido y la información que faltaría.
