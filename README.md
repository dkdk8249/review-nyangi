<div align="center">

<img src="assets/logo.png" width="120" alt="Review-Nyangi logo">

# 🐾 Review-Nyangi · 리뷰냥이

**Understand code, or anything else, by talking it through with a cat.**

An AI cat walks you through a codebase, a PR, your own question, or any topic or document, one stage at a time.
It explains with the code's own names, shows the real code, works one example with you, and only then asks you to think about what it taught. Your answer decides what comes next: go deeper, move on, or explain again more simply.

[English](README.md) · [한국어](README.ko.md)

`Claude skill` · `Claude Code plugin` · `12 languages` · `MIT`

</div>

```text
> 🐾 Review-Nyangi has arrived-nya! Let's tour `order-api` the way a team onboards a new colleague, meow~

📍 Course map 「Onboarding: order-api」
CH 1. Overview and structure map: what it does, how the layers connect
CH 2+. Flows × 2–3: Nyangi recommends, you pick
CH R. Common rules and your first task
Finale: explain it back, apply it · You keep: structure map, glossary, first-task checklist

❓ Warm-up
How familiar are you with Python and FastAPI-nya?
1. First time 2. A little 3. Used it at work 4. Know it well
```

---

## Contents

- [Why it exists: how Review-Nyangi was born](#why-it-exists-how-review-nyangi-was-born)
- [What it does](#what-it-does)
- [Languages and country settings](#languages-and-country-settings)
- [Install](#install)
- [Usage](#usage)
- [How a quest runs](#how-a-quest-runs)
- [Repository layout](#repository-layout)
- [Development and evals](#development-and-evals)
- [Contributing](#contributing)
- [License](#license)

---

## Why it exists: how Review-Nyangi was born

In November 2026, South Korea was shaken by an "AI cheating" scandal. The top scorer of the national tax-accountant exam admitted to taking the test with a hidden camera and answers produced by generative AI. Suspicion quickly spread to other high-stakes exams, including the LEET, Korea's law school admission test. One of those controversies, known online as the **"리트냥이 (LEET-nyangi) case"**, was argued about across the country, and days before the national college entrance exam the government convened a meeting on stopping AI-device cheating.

Under the headlines sat a question every developer quietly recognizes:

> **If an AI hands you the answer, whose skill is the score?**

Ask an AI "explain this code" and a wall of text appears. It feels like understanding. The next morning you open the same file and you're lost again. You got the answer; you didn't get the skill.

Review-Nyangi is built to run AI the other way around:

- **It never hands you a wall of text.** It explains one piece, shows where it lives in the code, and asks you to think about it before going on.
- **When it doesn't land, it explains again, more simply.** And if that doesn't help, it finds out why: a missing prerequisite gets a short, skippable tutorial.
- **You steer, and you can ask anything.** Go deeper, look sideways or move on; your own question turns into a sub-quest you work out together.

The name comes from the same place. "리트냥이" (LEET + *nyangi*, Korean for "kitty") became **"리뷰냥이"** (review + *nyangi*): not a cat that gets through a test with AI, but a cat that reviews and understands code *together with* AI. AI can be a tutor instead of a cheat sheet. That's all Review-Nyangi wants to prove, meow. 🐾

> **A note on the origin.** This project does not mock or judge any individual. Many allegations around the case were never confirmed, and judging people is not this project's business. Review-Nyangi deals with one question only: how we choose to use AI.

---

## What it does

| | Feature | What happens |
|---|---|---|
| 🗺️ | **Data-flow stages** | The code is split along the path the data travels (entry → validation → logic → storage → response), not file by file, into 3–5 chapter-sized stages. A "parcel" shows where the data is at every stage. |
| 📖 | **Teach, try one, then ask** | Each stage explains the idea in plain words using the code's own names, walks through the real code (`path:lines`) where it lives, works one example of exactly the reasoning the question needs (**Let's try one**), sums it up, and only then asks about a new case. **Nothing you were not taught is ever asked.** Analogies are seasoning: one line, only for a concept you said you did not know (`analogy more` / `analogy off`). For non-code topics the code walk becomes **key evidence** with its page, section or source. |
| ❓ | **Thinking questions, not tests** | Each stage ends with one question that makes you think: a prediction, a "what if this line were gone?", a why. It is self-contained (the class lines, signatures and the call it is about are right there, every name and constant defined), and the explanation above it is all you need. Your answer is judged for understanding, not wording, and never scored. |
| 🔄 | **Explained again, more simply** | If your reply shows it did not land, there is no hint ladder and no "try again": Nyangi names the mix-up kindly, explains from another side in smaller steps with commented code, and checks with a new, easier case. If that still does not land, it finds out why (a missing prerequisite, a lost thread) and helps there. |
| 🧭 | **You steer** | Once a stage lands, pick where to go: deeper into a detail, sideways (who calls this, what if it fails), or the next stage. `next`, `easier` and `deeper` work anytime. |
| 🎯 | **Warm-up + concept check** | A quick "how familiar are you with this stack?", then a list of the concepts the code actually uses, each with a one-line meaning, to pick the ones you already know. No quiz before teaching. The ones you did not pick are explained right before they are needed; the level (Kitten / House Cat / Tiger Cat) adapts as you go. |
| 🎓 | **Prerequisite tutorials** | 1–3 steps with a minimal example, then a bridge back to the repo. Always skippable. |
| 🔀 | **Sub-quests** | Ask your own question at any point and it becomes a mini quest. The main quest waits and resumes afterwards. |
| 👑 | **Finale + clear report** | You explain the whole flow to Nyangi in your own words and it fills the gaps; then 2–3 new situations (the same pattern elsewhere, a failure, a change request) to apply it; then a flow diagram, summary and review list. |
| 🏫 | **Onboarding course for a whole repo** | Overview and structure map → main flows you pick from Nyangi's recommendations → house rules and your first task → finale. Chapter recaps with automatic saves, and an onboarding pack to keep or share with the team: structure map, glossary, first-task checklist. |
| 📍 | **Easy-to-read messages** | Every message is made of labeled blocks, each with one emoji: 📍 status, 🐾 Nyangi's talk, ✅/🔄 response, 📖 explanation, ❓ thinking question, 🧭 where to next. Everything you need is in the message; you never have to open files or search. |
| ⚙️ | **Written ahead, updated in the background** | The whole quest is written into a quest file up front, so the conversation never waits. Side paths, tutorials, sub-quests and re-leveling are written by a background subagent (in Claude Code) while you keep talking. |
| 💾 | **Save & resume** | A copy-pasteable save block (and a file when possible). Paste it later to continue, even in a new chat. |
| 🌏 | **12 languages** | Country-specific cat speech, labels, commands, familiar examples and technical-term conventions. |

Modes:

- **Onboarding course** (a whole repo): "How does this project work?" Like a team onboarding a new colleague: overview and structure map first, then the main flows one by one (Nyangi recommends, you pick), then the house rules and your first task. Each chapter ends with a recap and an automatic save, and you keep an onboarding pack: structure map, glossary and first-task checklist
- **Flow quest**: one feature of a repo ("how does the calculate button work?"), traced in data-flow order
- **Change quest**: a PR, diff, branch or commit, starting with a "why was this changed?" briefing
- **Question quest**: "Where is the discount calculated?", where your question is the finale and you answer it yourself at the end
- **Knowledge quest**: any topic or document (a textbook chapter, standard, paper, manual, lecture notes). Stages follow how the idea flows, one real case travels through them (a water droplet through a treatment plant), and every claim points to your material or a cited source, or is labeled as general knowledge

---

## Languages and country settings

Review-Nyangi speaks the language you write in, and the cat sound is fused into the words in every language, the way Korean puts 냥 inside the verb ending ("했냥"). Grammar may bend; meaning never does, and code, technical terms and answer options are never touched. Each language has its own locale file with the character's local name, register, cat speech at three intensities, level names, labels, native command aliases, analogy worlds that feel familiar in that country, and how local developers name technical terms.

| Code | Language | Character | Cat speech | Levels | Familiar world (example) |
|---|---|---|---|---|---|
| `ko` | 한국어 | 리뷰냥이 | ~했냥, ~다냥, 안냥 | 아기냥 · 집냥이 · 호랑냥 | Parcel hub, chicken-shop orders |
| `en` | English | Review-Nyangi | correct-nya!, nyow, purr-fect | Kitten · House Cat · Tiger Cat | Pizza place, airport baggage |
| `ja` | 日本語 | レビューにゃんこ | 〜だにゃ, にゃんで, みんにゃ | 子猫 · 家猫 · トラ猫 | Ramen ticket machine, conveyor sushi |
| `zh-CN` | 简体中文 | 评审喵 | 对喵？, 喵懂, 奇喵 | 小奶猫 · 家猫 · 虎斑猫 | Food-delivery app, bubble-tea pickup |
| `zh-TW` | 繁體中文 | 評審喵 | 對喵？, 喵懂, 奇喵 | 小奶貓 · 家貓 · 虎斑貓 | Hand-shaken drink shop, MRT transfer |
| `es` | Español | Review-Nyangi | ¡ño pasa ñada!, ¡correcto-miau! | Gatito · Gato casero · Gato atigrado | Taquería, bank queue ticket |
| `fr` | Français | Review-Nyangi | gnon !, miaou-gnifique ! | Chaton · Chat d'appartement · Chat tigré | Boulangerie, La Poste |
| `de` | Deutsch | Review-Nyangi | nyein!, miautastisch! | Kätzchen · Hauskatze · Tigerkatze | Bäckerei, Bürgeramt number ticket |
| `pt-BR` | Português (BR) | Review-Nyangi | nhão!, miau-ravilhoso! | Filhote · Gato de casa · Gato tigrado | Delivery app, padaria |
| `vi` | Tiếng Việt | Review-Nyangi | đúng rồi-meo!, tuyệt meo vời | Mèo con · Mèo nhà · Mèo vằn | Food delivery, bus transfer |
| `id` | Bahasa Indonesia | Review-Nyangi | meongerti?, benar-meong! | Anak kucing · Kucing rumahan · Kucing belang | Ojek online, warung |
| `th` | ภาษาไทย | Review-Nyangi | เข้าใจแล้วเมี้ยว, เยี่ยมเมี้ยว | ลูกแมว · แมวบ้าน · แมวลายเสือ | Delivery rider, BTS transfer |
| other | any | Review-Nyangi | the local meow (miao, мяу, mjau, miyav…) | translated | local everyday services |

Settings you can change at any time:

| You type | Effect |
|---|---|
| `lang ja` (or `언어 일본어`, `言語 英語`…) | Switch language; progress and stage names carry over |
| `cat full` / `cat light` / `cat off` | Cat-speech intensity. `off` is handy for meetings and screen sharing |
| `level up` / `level down` | Explanation depth and question difficulty |
| `analogy more` / `analogy off` | More one-line analogies for new concepts / none at all |

Regional variants are picked from your writing (Traditional characters → `zh-TW`, Brazilian usage → `pt-BR`, British spelling → en-GB). Code, identifiers, paths and error text are never translated.

---

## Install

### 1. Claude apps (claude.ai, desktop)

1. Download **`review-nyangi.zip`** from [`dist/`](dist/) (open the file, then **Download raw file**).
2. Skills need code execution. On individual plans, turn on **Code execution and file creation** under **Settings › Capabilities**. On Team and Enterprise plans, an owner enables skills in organization settings.
3. Open **Customize › Skills**, click **+**, choose **Create skill › Upload a skill**, and upload the ZIP.
4. Turn the skill on and say "리뷰냥이 ㄱㄱ" or "Review-Nyangi, walk me through this repo".

A ZIP uploaded to the Claude apps does not update itself: when [CHANGELOG.md](CHANGELOG.md) shows a new release, download the ZIP again and re-upload it. Menu names can change; Anthropic's help article [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps. Skills you enable in your Claude account also load in Claude Code when you sign in with the same account.

### 2. Claude Code as a plugin (recommended for updates)

```bash
claude plugin marketplace add dkdk8249/review-nyangi
claude plugin install review-nyangi@review-nyangi
```

Or both at once from inside a session (Claude Code v2.1.275 or later):

```text
/plugin install review-nyangi --marketplace dkdk8249/review-nyangi
```

**Turn on auto-update** so every push to this repository reaches you without doing anything:

1. In Claude Code, run `/plugin`, open **Marketplaces**, select **review-nyangi**, and turn on **auto-update**.
2. The plugin has no pinned `version`, so each commit on `main` counts as a new version. After a session starts, Claude Code checks in the background and downloads it; when you see `Plugin updated … Run /reload-plugins to apply`, run `/reload-plugins` (or just start a new session).

**Update now, by hand**: `/plugin` → **Installed** → review-nyangi → **Update now** (or **Marketplaces** → review-nyangi → **Update marketplace**), or `claude plugin update review-nyangi@review-nyangi` in the shell, then `/reload-plugins`. Note that `/reload-plugins` on its own only reloads the copy already on disk; it does not download anything. `claude plugin list` shows the installed version (the commit it came from). If your machine has no GitHub SSH key, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` so installs and updates from inside a session use HTTPS.

**Which version am I running?** The first message ends its recon line with the version (`v1.8.3`). If you still see the old layout (`🔍 Key code`, `💡 Analogy ↔ code`, `Quiz`, `👉 Your answer`), an old copy is running. There are three places one can come from:
- **The plugin did not update.** Run `claude plugin list`. If the update fails (often an SSH error on Windows), re-add the marketplace over HTTPS and reinstall:
  ```bash
  claude plugin uninstall review-nyangi@review-nyangi
  claude plugin marketplace remove review-nyangi
  claude plugin marketplace add https://github.com/dkdk8249/review-nyangi.git
  claude plugin install review-nyangi@review-nyangi
  ```
- **An old manual copy** in `~/.claude/skills/review-nyangi` (Windows: `%USERPROFILE%\.claude\skills\review-nyangi`) or your project's `.claude/skills/review-nyangi`. It does not update with the plugin and can be picked instead of it: delete it.
- **An old ZIP uploaded to claude.ai.** Skills enabled on your claude.ai account can also load in Claude Code when you sign in with the same account. Upload the new ZIP or turn the old one off in claude.ai's skill settings.

Then start a new session and check for `v1.8.3` in the first message.

### 3. Claude Code, manual copy

```bash
git clone https://github.com/dkdk8249/review-nyangi.git
cp -r review-nyangi/skills/review-nyangi ~/.claude/skills/        # every project
# or: cp -r review-nyangi/skills/review-nyangi .claude/skills/   # this project only
```

Start `claude`, then describe what you want to understand, or type `/review-nyangi`.

---

## Usage

### Start a quest

| Mode | Say something like |
|---|---|
| Onboarding course | "리뷰냥이 ㄱㄱ, 이 프로젝트 온보딩해 줘" · "Review-Nyangi, onboard me onto this repo" · "レビューにゃんこ、このプロジェクトの流れを教えて" |
| Flow quest | "계산 버튼 누르면 결과 나오기까지 흐름 파악하고 싶어" · "walk me through how checkout works" |
| Change quest | "이 PR 뭐가 바뀐 건지 리뷰냥이로 파악하고 싶어 (#123)" · "walk me through this diff step by step" |
| Question quest | "주문 할인은 어디서 계산돼? 같이 따라가 보자" · "where is auth checked? walk me to it instead of just telling me" |
| Knowledge quest | "리뷰냥이, 이 정수처리 노트로 퀘스트 하자" (attach the file) · "Review-Nyangi, teach me Bayes' theorem as a quest" · "レビューにゃんこ、この論文をクエストで教えて" |
| Resume | Paste a `💾 REVIEW-NYANGI SAVE` block, or say "리뷰냥이 이어하기" / "continue review-nyangi" |

The first reply is always a **quest map** (stage names only, no spoilers) and a **warm-up** question (how familiar are you with this stack?). Then a concept check: pick the concepts you already know (nothing is quizzed before it is taught). Then each stage explains, walks the real code, works one example with you and asks one thinking question about what it taught; answer with a letter, a number or your own words, or say `easier`, `deeper`, `next`, or ask anything.

### Commands

English commands always work; every locale adds native aliases (see `skills/review-nyangi/references/locales/`).

| Command | 한국어 | 日本語 | What it does |
|---|---|---|---|
| `next` | 다음 | 次へ | Move on to the next stage |
| `easier` | 더 쉽게 | もっとやさしく | Explain the current point again, more simply |
| `deeper` | 더 깊게 | もっと深く | Go one level deeper into the current point |
| `hint` | 힌트 | ヒント | A small nudge for the current question |
| `map` | 맵 | マップ | Show the progress map |
| `save` | 세이브 | セーブ | Print a save block |
| `skip` | 스킵 | スキップ | Skip the tutorial in progress |
| `level up` / `level down` | 난이도 업 / 다운 | レベルアップ / ダウン | Change difficulty |
| `analogy more` / `analogy off` | 비유 더 / 비유 끄기 | たとえ多め / たとえなし | More or no analogies |
| `answer only` | 정답만 | 答えだけ | Skip the quest and just answer the question |
| `lang <code>` | 언어 | 言語 | Switch language |
| `cat full/light/off` | 냥체 풀/살짝/끄기 | 猫語 全開/控えめ/オフ | Cat-speech intensity |
| *(ask a question)* | *(질문하기)* | *(質問する)* | Opens a sub-quest |

### Save and resume

```text
💾 REVIEW-NYANGI SAVE v2
lang: en
cat: full
mode: A
target: order-api (local repo)
base: 3ca606b
level: 2
stages:
  [x] 1 The way in | app/main.py, app/routers/orders.py, app/schemas.py | bad body → 422, handler never runs
  [>] 2 Who does the work | app/deps.py | question asked
  …
```

Paste the block into any new chat. Review-Nyangi checks whether the code changed since `base`, recaps the story so far, and replays the current stage.

More: full transcripts in [`docs/demo.md`](docs/demo.md), and complete walkthroughs in [`example-session.ko.md`](skills/review-nyangi/references/example-session.ko.md) and [`example-session.en.md`](skills/review-nyangi/references/example-session.en.md).

---

## How a quest runs

```mermaid
flowchart TD
  R["Recon: one data flow, a parcel, side paths"] --> M["Quest map + warm-up, then concept check"]
  M --> S["STAGE n: explanation + code walk + let's try one → one thinking question"]
  S --> A{"Your reply"}
  A -- "it landed" --> B{"Where to next?"}
  B -- "deeper / sideways" --> P["Side path"] --> B
  B -- "next" --> S
  B -- "finale" --> F["Finale: explain it back → apply it → clear report"]
  A -- "not yet" --> E["Easier, more detailed explanation → new check"] --> A
  E -. "still not" .-> T["Find why: tutorial or recap"] --> S
  A -- "a question" --> Q["Sub-quest"] --> S
```

---

## Repository layout

```text
review-nyangi/
├── .claude-plugin/
│   ├── plugin.json            # Claude Code plugin manifest
│   └── marketplace.json       # lets people install with `claude plugin install`
├── skills/review-nyangi/      # the skill itself
│   ├── SKILL.md               # core rules (language-neutral)
│   └── references/
│       ├── locales/           # ko en ja zh-CN zh-TW es fr de pt-BR vi id th + _fallback
│       ├── onboarding.md      # mode A: onboarding course for a whole repo, onboarding pack
│       ├── quest-engine.md    # quest file, background quest writer, concurrency
│       ├── knowledge-quests.md# mode D: any topic or document, evidence and sources
│       ├── quiz-patterns.md   # thinking questions, taught-before-asked, re-explanations, branches, concept checklists
│       ├── prereq-tutorials.md# 18 prerequisite concepts with minimal examples
│       ├── example-session.ko.md
│       └── example-session.en.md
├── evals/                     # test cases for `claude plugin eval`
├── examples/                  # samples to try (FastAPI order API, WPF MVVM app, a PR diff, study notes)
├── docs/demo.md               # demo transcripts in several languages
├── dist/review-nyangi.zip     # ready to upload to Claude
├── scripts/build-zip.sh       # rebuild the ZIP
└── CHANGELOG.md             # what changed in each version
```

---

## Development and evals

```bash
# validate the plugin and the skill
claude plugin validate .

# run the eval cases (real, billed model runs)
claude plugin eval . --scaffold --allow-tools Write,Edit,Bash

# rebuild the upload ZIP after editing the skill
./scripts/build-zip.sh
```

Each folder in [`evals/`](evals/) holds a prompt, the expected outcome and one grader per checkable statement. Cases cover the Korean, Japanese and English locales, all four modes, and resuming with an open sub-quest.

Try it yourself on the samples in [`examples/`](examples/): `order-api` (Python, FastAPI), `PipeFlowCalc` (C#, WPF MVVM), `coupon-expiry.diff` (a PR that fixes expired coupons) and `knowledge/water-treatment-notes.md` (Korean study notes for a knowledge quest).

---

## Contributing

New languages, better analogies for your country, and fixes are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Adding a language is a single file: copy `references/locales/en.md`, translate it, and make the analogy worlds feel like home.

---

## License

[MIT](LICENSE) © 2026 dkdk8249
