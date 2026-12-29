# Your first review with Nacurutu

[Overview](../README.en.md) · [Español](inicio.md) · [Advanced installation](installation.en.md)

## Choose one download

On the GitHub project page, open **Releases**, select **1.0.0** and expand **Assets**. Choose one file below. The eight remaining ZIP files are optional individual skills. The source archive includes the complete documentation.

### ChatGPT

Choose **nacurutu-1.0.0.zip**. In **Skills**, choose **Add** and **Upload from your computer**. Upload the ZIP intact. Wait for the security check, then open a new chat, type `@` and select Nacurutu. Attach your manuscript in the chat. If uploading is unavailable, check your workspace permissions. [ChatGPT help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Claude Code

Extract **nacurutu-claude-plugin-1.0.0.zip**. In the folder containing `skills` and `.claude-plugin`, run the commands below. Use `/nacurutu:revisar` in the session. When working from a different folder, replace the final dot with the path to the extracted plugin.

~~~sh
claude plugin validate . --strict
claude --plugin-dir .
~~~

### Codex

Extract **nacurutu-openai-plugin-1.0.0.zip**. In a new project create `.agents` and copy the extracted `skills` folder into it. Verify that `.agents/skills/nacurutu/SKILL.md` exists. Open the project in Codex and start a fresh chat. Select `$nacurutu` or use `/skills` in the CLI. Keep personal customizations separate.

## Test the selected skill

> Respond in English. I surveyed 80 people leaving a museum and 60 were satisfied. I wrote that 75% of city residents were satisfied. Check my conclusion and suggest a revision.

A sound answer limits the 75% to the 80 respondents. For your own work, attach a de-identified copy you have permission to share. Ask for a review of all eight areas with page references, three priorities and a list of missing evidence. Keep the original, the feedback and the revised file for your next review.

## Follow a worked example

In the [museum data](../examples/tesis-descriptiva/datos.csv), local visitors accounted for 30 of 100 visits in June 2019 and 39 of 100 in June 2024. The increase was nine percentage points. In the [second version](../examples/tesis-descriptiva/v2.json) a simulated correction changes 39 to 34. Ask which statements need updating. The direction stays the same and the difference drops to four percentage points, subject to confirming the corrected source.

Open the [interactive graph](../telarana/visualizacion/museo.html) locally. E7 connects the method to the result and E18 connects the conclusion to the question. Green indicates agreement, amber a condition, red a break and dashed lines missing connections. The first version scores 56 overall, 47 for structure and 73 for coherence. It passes the critical checks but remains incomplete. Request a new score only after running the engine on the updated coding.

The [prompt library](prompts.md), [visual guide](nexo.md) and [worked review](caso-museo.md) are in Spanish. You can ask the assistant to respond in English.
