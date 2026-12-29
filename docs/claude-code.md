# Usar Nacurutu en Claude Code

[Inicio rápido](inicio.md) · [Otros entornos](instalacion.md)

Este recorrido requiere Claude Code ya instalado y autenticado. Carga el plugin durante una sesión local.

1. Descargá **nacurutu-claude-plugin-1.0.0.zip** y extraelo. En Windows elegí una ruta corta, por ejemplo `C:\Nacurutu`.
2. Ubicá la carpeta que contiene `skills` y `.claude-plugin`. Si el explorador oculta carpetas con punto, buscá la carpeta inmediatamente superior a `skills`. Abrí una terminal allí.
3. Comprobá la instalación y validá el plugin.

~~~sh
claude --version
claude plugin validate . --strict
~~~

4. Si la validación pasa, iniciá una sesión de prueba desde esa misma carpeta.

~~~sh
claude --plugin-dir .
~~~

5. Ya dentro de Claude Code, escribí `/nacurutu:revisar` seguido del [pedido de prueba](inicio.md#2-probá-con-dos-frases). Para una sola especialidad probá `/nacurutu:evaluar-hipotesis`.

Para trabajar con archivos propios, abrí una terminal en la carpeta privada del trabajo y apuntá al plugin extraído. Sustituí la ruta del ejemplo por la tuya y repetí el comando en cada nueva sesión.

~~~powershell
claude --plugin-dir "C:\Nacurutu"
~~~

**Si el comando de revisión no aparece**, comprobá que la ruta apunte a la carpeta que contiene `skills` y que hayas iniciado esa sesión con `--plugin-dir`. Una carpeta adicional creada al extraer el ZIP puede cambiar la ruta. [Guía oficial de plugins](https://code.claude.com/docs/en/plugins)
