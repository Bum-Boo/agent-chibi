# Agent Chibi

[English](README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **中文**

![Agent Chibi — Serie, Frieren, Fern & Lucy](examples/lineup.png)

<p align="center">
  <a href="examples/serie.png">Serie</a>　·　<a href="examples/frieren.png">Frieren</a>　·　<a href="examples/fern.png">Fern</a>　·　<a href="examples/lucy.png">Lucy</a>
</p>

## 让你的 AI 助手拥有专属头像。

用一个名字、一张草图或几句描述，为助手们画一组风格统一、又能一眼分辨的头像。

> [!TIP]
> 想画出接近示例的效果，推荐使用 **ChatGPT 图像生成（ImageGen）**。赛丽艾和菲伦的头像就是用它画的。不同工具对同一提示词的理解可能有所不同。

## 01　直接在 ChatGPT 中试试

上传[菲伦](examples/fern.png)作为画风参考，把下面的角色描述换成你自己的助手。

> 我的研究助手是一位有薄荷绿色头发、戴星星发夹的图书管理员。请按照参考图的歪头角度、黑色胶囊形眼睛和炭灰色背景，画一张正方形头像。省略嘴巴，脸占满画面，只露出一点肩膀。

## 02　安装技能

使用 Codex 时，在项目根目录运行以下命令，然后在该项目中新建会话。其他工具请将整个文件夹放入对应的技能目录。

```sh
git clone https://github.com/Bum-Boo/agent-chibi.git .agents/skills/agent-chibi
```

### 给团队画一组头像

> 用 agent-chibi 给银发档案员和围红围巾的黑猫秘书画一组同风格头像，分别保存为 512 像素的 PNG 图片。

如果没有图像生成工具，技能会返回可直接使用的提示词。图像服务可能有用量限制或收费。

## 03　设置头像

**Orca**　若有兼容的本地连接工具，可以请助手设置头像。先备份旧头像，再读取新头像进行核对。

**Hermes Agent · Grok Bot · Discord · Telegram**　如果应用或关联的聊天平台支持编辑个人资料，请手动上传 PNG。

本项目未附带自动上传工具。

<details>
<summary>按尺寸导出　·　512 / 1024 PNG</summary>

可选功能，需要 Python 3.9 及以上版本和 Pillow 10 及以上版本。请使用不小于目标尺寸的正方形原图。已有文件不会被覆盖。

```sh
python -m pip install "Pillow>=10"
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 512
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 1024
```

</details>

---

[SKILL.md](SKILL.md)　·　[画风指南](references/style.md)　·　[设置步骤](references/profiles.md)

**致谢**　本项目受 [Grokbot Chibi](https://grokbotchibi.fun/ja) 启发，由爱好者独立制作。[MIT 许可证](LICENSE) 仅适用于代码和操作指南，不包括示例图片及角色。
