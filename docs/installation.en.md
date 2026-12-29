# Installing Nacurutu 1.0.0

[Quick start](start.en.md) · [Español](instalacion.md) · [Overview](../README.en.md)

Choose one installation per environment. Compare your ZIP's SHA-256 with its row in `SHA256SUMS-1.0.0.txt` using `Get-FileHash .\nacurutu-1.0.0.zip` in PowerShell or `shasum -a 256 nacurutu-1.0.0.zip` on macOS or Linux.

- **ChatGPT** — upload `nacurutu-1.0.0.zip` as a skill where supported. Select Nacurutu via `@` in ChatGPT.
- **Individual** — use `nacurutu-coordinador-1.0.0.zip` for integrated reviews or a specialist identifier followed by `-1.0.0.zip`. The main and coordinator packages share an identifier.
- **Claude Code** — extract `nacurutu-claude-plugin-1.0.0.zip`. Inside the plugin root run `claude plugin validate . --strict` and `claude --plugin-dir .`. Try `/nacurutu:revisar` or `/nacurutu:evaluar-hipotesis`.
- **Codex** — use `nacurutu-openai-plugin-1.0.0.zip` where plugin loading is enabled or install from source. Try `$nacurutu` or `$evaluar-hipotesis`.

## From source

Use Python 3.10+ with its standard library. Keep paths short on Windows. Run from the source root, using `python3` where appropriate. Choose a new external project without an existing `.agents` directory.

~~~sh
python -B scripts/instalar.py ../review-demo
python -B scripts/instalar.py ../review-demo --verificar
~~~

For personal installation replace `../review-demo` with `--personal` in both commands. Preserve existing skills. To uninstall, remove only the copies installed for this version after checking for personal edits.

Start a new chat in the project and try the [museum prompt](../README.en.md). If discovery fails, point to `.agents/skills/nacurutu/SKILL.md`. The installer does not install a model. For a local graph test use a new output directory from the source root.

~~~sh
python -B tools/consistency/revisar.py telarana/ejemplos/museo.json ../museum-review
~~~

Open the resulting HTML locally. Keep evidence and outputs private. Availability of skills and script execution depends on the host.
