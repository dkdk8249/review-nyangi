# Changelog

## 1.6.0 — 2026-12-09
- **Talk it through, not a quiz**: the goal is understanding the code with Nyangi. Each stage explains, walks the real code and ends with one *thinking question*; the reply is read for understanding, never scored.
- **Explained again, more simply**: when a reply shows something did not land, there is no hint ladder and no retrying the same question. Nyangi names the mix-up, explains again in smaller steps from another side, and checks with a new, easier case. If that still does not land, it looks for the cause (missing prerequisite → tutorial, lost thread → recap).
- **Branches**: once a stage lands, the user picks where to go: deeper, sideways (caller, failure path) or the next stage. New commands `next`, `easier`, `deeper` in every locale.
- **Warm-up + level test**: the first message is the map and a short "how familiar are you with this stack?" question; the code level test follows one question at a time.
- **Finale** replaces the boss: explain the whole flow back to Nyangi (it fills the gaps), apply it to 2–3 new situations, then the clear report.
- **Delivery**: hosts that collapse text written before a tool call hid the explanation and code above the pick list. Teaching messages are now the turn's final reply; the pick list is used only after a verbatim message tool (`SendUserMessage`) or for prompts that need nothing else on screen. The pick-list question must be answerable on its own, and option descriptions stay empty.
- **Nothing to look up**: every name, number, ID and constant in a question is defined on screen (`#define ID_FILE_SAVE 2001 // the Save command's ID`), and the user is never asked to open, search or run anything. MFC command-routing tutorial added.
- Quest file format and writer prompts updated (re-explanation, easier check, branches, side paths); locales gained the new labels; examples, demos, READMEs and evals rewritten; new eval `ko-not-understood-reexplain`. README update steps corrected: `/reload-plugins` reloads the copy on disk, **Update now** or `claude plugin update` downloads the new version.

## 1.5.0 — 2026-12-09
- **Clear message layout**: every message is made of blocks, each marked by one emoji: `📍` status, `> 🐾` Nyangi's talk, `✅`/`❌` result, `📖` explanation, `❓` question (plus `🏆` clear report and `💾` save). No other emoji anywhere, so status, chatter, the lesson and the question are easy to tell apart.
- **Explain first, then ask**: a stage explains the idea in plain words with the analogy woven in, walks through the real code (or material) where it lives, sums it up, and only then asks one question that the explanation alone lets you answer. The separate "cat analogy" and "analogy ↔ code" sections are gone.
- **Bigger stages**: a stage is a chapter (a layer, component or phase with 1–3 related ideas), not one line. Repo quests now have 3–5 stages, change quests 2–4, question quests 1–3, knowledge quests 3–5. A PR's "why" briefing opens the first stage instead of being a stage of its own.
- **The boss applies**: no explanation and no hint up front; new situations (the same pattern elsewhere, a failure, a change request) solved with what the stages taught, one question at a time.
- Locale files gained the block labels (Explanation / Question / Hint / In the code / In the material / Takeaway) and lost emoji in labels, level names and voice samples. Examples, demos and READMEs rewritten in the new layout; every eval case gained a block-layout grader.
- Internal sample class names in `SKILL.md` replaced with neutral ones (`CBaseWnd`, `CPipeWnd`).

## 1.4.0 — 2026-12-09
- **Quest engine**: the quest is written ahead into `.review-nyangi/quests/<slug>.md` (stages, self-contained quizzes, answer keys, misconceptions, hints, variants, boss). Correct answers move on instantly. A background **quest writer** subagent writes tutorials, extends keys, finishes sub-quests and re-levels upcoming stages while the guide keeps talking. See `references/quest-engine.md`.
- **Self-contained questions**: every question shows the minimal structure needed to answer (class and inheritance lines, signatures, the call line); names in the question must be defined on screen. The choice-UI `question` repeats the essential structure in one or two lines, and option descriptions stay empty.
- **Teach first, then test**: a quiz that needs a weak or unknown prerequisite is preceded by a short, skippable tutorial; level-test weak spots are taught just before the stage that needs them.
- New "bad vs good" self-contained question example in `quiz-patterns.md`; eval graders check that question names are defined on screen.

## 1.3.0 — 2026-12-09
- **One question per message**: level test, stage quizzes, boss, tutorial checks and diagnostic questions all come one at a time (`Q1/3`, `BOSS 2/3`).
- **The code is in the question**: every question about code shows the exact lines it asks about (`path:lines`) inside the question; knowledge quests do the same with the evidence excerpt.
- **Choice UI**: where the environment has a pick-from-a-list tool (Claude Code `AskUserQuestion`), multiple-choice answers are picked from a list; the free-text box still takes "don't know", `hint`, commands or a counter-question. Options never mark a recommended answer.
- **Auto-update from git**: `plugin.json` no longer pins `version`, so each commit on `main` is a new version for Claude Code users who turn on auto-update for the marketplace.
- Examples, demos, eval graders and both READMEs updated.

## 1.2.0 — 2026-12-09
- **Fused cat speech in every language**, the way Korean puts 냥 inside the verb ending ("했냥"): glued endings (`correct-nya!`, `¡correcto-miau!`), sound swaps (`nyow`, `ño pasa ñada`, `gnon`, `nyein`, `nhão`, `にゃんで`, `meongerti`), and puns (`purr-fect`, `喵懂`, `miautastisch`). Grammar may bend; meaning may not.
- Guard rule: never fuse into code, identifiers, technical terms, numbers, the concept being taught, or quiz options and answers.
- English example session, demo and README updated to the new voice.

## 1.1.0 — 2026-12-09
- **Knowledge quests (mode D)**: any topic or document, not just code. Stages follow how the idea flows, one real case travels through them, and key code becomes key evidence with page, section or source. Unsourced claims are labeled as general knowledge. See `skills/review-nyangi/references/knowledge-quests.md`.
- New quiz types for knowledge: apply to a new case, calculation, spot the error; boss: explain it to a friend.
- "A tutor, not an answer machine": requests that look like answering a live exam are taught as a quest instead.
- English cat speech now works like Korean 냥체: a sentence-final tag on nearly every sentence (`…, mew!`, `…, meow~`).
- Locale labels for key evidence and sources in all 12 languages.
- New sample `examples/knowledge/water-treatment-notes.md` and eval case `ko-knowledge-quest-first-turn`.

## 1.0.0 — 2026-12-09
- First public release: repo, change and question quests; level test; wrong-answer diagnosis; skippable prerequisite tutorials; sub-quests; boss stage; save/resume.
- 12 locales (ko, en, ja, zh-CN, zh-TW, es, fr, de, pt-BR, vi, id, th) plus a fallback for any other language.
- Claude Code plugin + marketplace manifest, upload ZIP for Claude apps, eval cases, sample projects and demos.
