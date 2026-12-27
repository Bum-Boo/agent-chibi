# Agent Chibi

[English](README.md) | [한국어](README.ko.md) | **日本語** | [中文](README.zh-CN.md)

![Agent Chibi — Serie, Frieren, Fern & Lucy](examples/lineup.png)

<p align="center">
  <a href="examples/serie.png">Serie</a>　·　<a href="examples/frieren.png">Frieren</a>　·　<a href="examples/fern.png">Fern</a>　·　<a href="examples/lucy.png">Lucy</a>
</p>

## AIエージェントに、あなただけの顔を。

名前やラフ画、短い説明から、ひと目で誰かわかるおそろいのアイコンを作れます。

> [!TIP]
> 作例に近づけるなら、ゼーリエとフェルンの制作に使った **ChatGPT の画像生成（ImageGen）** がおすすめです。同じ指示でも生成ツールによって仕上がりは変わります。

## 01　ChatGPT で試す

[フェルン](examples/fern.png)を絵柄の見本として添付し、下の例を自分のアシスタントに合わせて書き換えてください。

> 私の研究助手は、ミント色の髪に星のヘアピンをつけた司書です。見本と同じ首の傾き、黒いカプセル形の目、チャコールの背景で正方形のアイコンを描いて。口は描かず、顔を大きく、肩は少しだけ見せて。

## 02　スキルをインストール

Codex ではプロジェクトのルートで次のコマンドを実行し、そのプロジェクトで新しいセッションを開きます。他のツールではフォルダーごとスキル用ディレクトリに入れてください。

```sh
git clone https://github.com/Bum-Boo/agent-chibi.git .agents/skills/agent-chibi
```

### チームでそろえる

> agent-chibi で銀髪の記録係と赤いマフラーを巻いた黒猫の秘書を同じ絵柄で描いて。512px の PNG で1枚ずつ保存して。

画像生成が使えない場合はプロンプトを返します。利用するサービスによっては料金や利用制限が適用されます。

## 03　プロフィールに設定

**Orca**　対応するローカル連携があれば、エージェントに設定を依頼できます。元の画像を保存し、変更後の画像を読み戻して確認します。

**Hermes Agent · Grok Bot · Discord · Telegram**　アプリや連携先のチャットでプロフィールを編集できる場合は、PNG を手動で登録します。

自動アップロード機能は付属しません。

<details>
<summary>サイズ別に書き出す　·　512 / 1024 PNG</summary>

任意の機能です。Python 3.9 以上と Pillow 10 以上が必要です。出力サイズ以上の正方形の原画を使います。既存ファイルは上書きしません。

```sh
python -m pip install "Pillow>=10"
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 512
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 1024
```

</details>

---

[SKILL.md](SKILL.md)　·　[絵柄ガイド](references/style.md)　·　[設定手順](references/profiles.md)

**クレジット**　[Grokbot Chibi](https://grokbotchibi.fun/ja) に着想を得た非公式ファンプロジェクトです。[MIT ライセンス](LICENSE) はコードと手順のみに適用され、作例画像とキャラクターは対象外です。
