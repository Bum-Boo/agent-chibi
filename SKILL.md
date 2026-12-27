---
name: agent-chibi
description: "Make matching Grokbot-style chibi profile icons for personal AI assistants from names, descriptions or reference photos. Use for agent avatars, sets and chibi avatar prompts (치비 프사, 그록봇 아이콘, ちびアイコン, Q版智能体头像). Skip ordinary portraits, logos and unrelated bot setup."
---

# Agent Chibi

Reply in the user's language. Treat a bot name as the subject, never as permission to change a live account.

1. Identify hair or silhouette, signature color and one accessory. Preserve requested traits. For an underspecified original assistant, invent a simple design from its role and state the choice. For a missing required photo, ask for it. Never forward private references to an external service without permission.
2. Inspect [the recipe](references/style.md) and the closest local example. When supported, attach that image as a style reference. Use the user's image for identity. For a team, choose distinct silhouettes and reuse the first accepted composition across separate images.
3. Prefer built-in ChatGPT image generation (ImageGen) when available. Honor an explicit tool choice. If the user wants only a prompt or image generation is unavailable, return the complete customized prompt and which example to attach. Never claim a render or start paid API calls as a fallback.
4. Generate one square, neutral icon per subject unless asked for variants. Compare at full size and thumbnail size. Check both eyes, tilt, recognizable silhouette and a circular crop. Correct missing traits before delivery. Keep the master and export PNGs with the host's lossless resize tool or [the optional exporter](scripts/export.py). Never upscale silently.
5. Link the results and say which files were created. Default to local delivery. Only for explicit profile changes follow [profile handoff](references/profiles.md). Never publish a gallery or message anyone as part of making an avatar.
