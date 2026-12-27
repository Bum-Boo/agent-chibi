# Agent Chibi

**English** | [한국어](README.ko.md) | [日本語](README.ja.md) | [中文](README.zh-CN.md)

![Agent Chibi — Serie, Frieren, Fern & Lucy](examples/lineup.png)

<p align="center">
  <a href="examples/serie.png">Serie</a>　·　<a href="examples/frieren.png">Frieren</a>　·　<a href="examples/fern.png">Fern</a>　·　<a href="examples/lucy.png">Lucy</a>
</p>

## Give your AI agents a face.

Turn a name, a sketch or a few words into a set of portraits you can tell apart at a glance.

> [!TIP]
> We recommend **ChatGPT image generation (ImageGen)** for the closest match. We used it for Serie and Fern. Other generators can interpret the same prompt differently.

## 01　Try it in ChatGPT

Attach [Fern](examples/fern.png) as a style sample. Copy this request and swap in your own assistant.

> Draw a square avatar for my research assistant, a mint-haired librarian with a star clip. Match the sample’s head tilt, black capsule eyes and charcoal background. Keep the mouth hidden. Show only the head and a hint of shoulders.

## 02　Install the skill

For Codex, run this from your project root. Start a new session in that project. For other skill hosts, place the whole folder in their skills directory.

```sh
git clone https://github.com/Bum-Boo/agent-chibi.git .agents/skills/agent-chibi
```

### Make a team

> Use agent-chibi to make two matching avatars for my agents, a silver-haired archivist and a black cat with a red scarf. Save separate 512 px PNGs.

If image tools are unavailable, the skill returns a ready-to-use prompt. Your image provider’s limits and fees may apply.

## 03　Set a profile picture

**Orca**　Ask your agent to apply the PNG using a compatible local adapter. It should back up the old picture and read the new one back.

**Hermes Agent · Grok Bot · Discord · Telegram**　Use the PNG in the profile editor of your app or connected chat service, where available.

No automatic upload is bundled.

<details>
<summary>Export sizes　·　512 / 1024 PNG</summary>

Optional with Python 3.9+ and Pillow 10+. Use a square master at least as large as the target. Existing files are preserved.

```sh
python -m pip install "Pillow>=10"
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 512
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 1024
```

</details>

---

[SKILL.md](SKILL.md)　·　[Style guide](references/style.md)　·　[Profile steps](references/profiles.md)

**Credits**　Inspired by [Grokbot Chibi](https://grokbotchibi.fun/ja). Independent fan project. The [MIT license](LICENSE) covers code and instructions only. Example illustrations and characters are excluded.
