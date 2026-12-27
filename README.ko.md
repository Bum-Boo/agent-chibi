# Agent Chibi

[English](README.md) | **한국어** | [日本語](README.ja.md) | [中文](README.zh-CN.md)

![Agent Chibi — Serie, Frieren, Fern & Lucy](examples/lineup.png)

<p align="center">
  <a href="examples/serie.png">Serie</a>　·　<a href="examples/frieren.png">Frieren</a>　·　<a href="examples/fern.png">Fern</a>　·　<a href="examples/lucy.png">Lucy</a>
</p>

## AI 에이전트에게 얼굴을 선물하세요.

이름이나 그림 한 장, 짧은 설명만 있으면 돼요. 여러 비서가 같은 방에 있어도 얼굴만 보고 누가 답했는지 알 수 있어요.

> [!TIP]
> 예시와 비슷한 그림체를 원한다면 **ChatGPT 이미지 생성(ImageGen)** 을 추천해요. 제리에와 페른도 이 방식으로 만들었어요. 생성기에 따라 같은 프롬프트도 다르게 그려질 수 있어요.

## 01　ChatGPT에서 바로 그려보기

[페른](examples/fern.png)을 그림체 참고용으로 첨부하고 아래 문장에서 비서의 특징만 바꿔 보세요.

> 내 연구 비서는 민트색 머리에 별 머리핀을 한 사서야. 참고 이미지처럼 고개를 기울이고 검은 캡슐 모양 눈과 차콜 배경을 살려서 정사각형 프사를 그려줘. 입은 생략하고 얼굴과 어깨 끝만 보여줘.

## 02　스킬 설치하기

Codex는 프로젝트 최상위 폴더에서 아래 명령을 실행한 뒤 그 프로젝트에서 새 세션을 열어 주세요. 다른 도구는 스킬 폴더에 저장소 전체를 넣어 주세요.

```sh
git clone https://github.com/Bum-Boo/agent-chibi.git .agents/skills/agent-chibi
```

### 팀으로 맞추기

> agent-chibi로 은발 기록관과 빨간 목도리를 한 검은 고양이 비서의 프사를 같은 그림체로 만들어줘. 각각 512px PNG로 저장해줘.

이미지 도구가 없으면 바로 쓸 수 있는 프롬프트를 드려요. 이미지 서비스에 따라 사용량 제한이나 요금이 적용될 수 있어요.

## 03　프로필에 적용하기

**Orca**　호환되는 로컬 연동 도구가 있다면 에이전트에게 적용을 요청하세요. 기존 사진을 백업하고 변경된 사진을 다시 읽어 확인하는 절차가 있어요.

**Hermes Agent · Grok Bot · Discord · Telegram**　앱이나 연결된 메신저에서 프로필 편집을 지원하면 PNG를 직접 등록하세요.

자동 업로드 도구는 포함하지 않았어요.

<details>
<summary>크기별로 내보내기　·　512 / 1024 PNG</summary>

선택 기능으로 Python 3.9 이상과 Pillow 10 이상이 필요해요. 원하는 크기 이상의 정사각형 원본을 사용하세요. 기존 파일은 덮어쓰지 않아요.

```sh
python -m pip install "Pillow>=10"
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 512
python .agents/skills/agent-chibi/scripts/export.py master.png avatars --size 1024
```

</details>

---

[SKILL.md](SKILL.md)　·　[그림체 가이드](references/style.md)　·　[프로필 적용 절차](references/profiles.md)

**출처**　[Grokbot Chibi](https://grokbotchibi.fun/ja)에서 영감을 받은 비공식 팬 프로젝트입니다. [MIT 라이선스](LICENSE)는 코드와 지침에만 적용되며 예시 이미지와 캐릭터는 제외됩니다.
