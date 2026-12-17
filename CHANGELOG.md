# Changelog

## 1.8.3 — 2026-12-17
- **Multiple choice is always a pick list** (Claude Code `AskUserQuestion`): thinking questions with options, easier checks, tutorial checks, finale questions, branches, the warm-up, the concept check and go/skip offers. Short-answer and explain-back questions stay text.
- Order per turn: the blocks first (through `SendUserMessage` when available), then the list as the last thing; the list's question restates the facts in 1–4 lines so it stands on its own. Options: label `A`–`D`, description = the option text word for word, nothing else.
- New command `choices off` / `choices on` (and switching automatically when the user says the explanation got folded or they prefer typing). Locales gained the aliases. Version tag `v1.8.3`.

## 1.8.2 — 2026-12-17
- **Concept, not code reading**: questions ask about the idea a stage taught (why, what the user sees, which part decides, what would break). The facts a question needs are stated in 1–4 plain lines; the question block has at most one code excerpt of 5 lines or fewer (plus the input it is about). A stack of excerpts that must be traced line by line is now a listed pitfall.
- When an answer depends on a chain of calls, the stage explanation teaches the chain as a numbered flow in words, and "what if this line is deleted?" questions name every writer and reader of the state in words instead of showing all their code.
- `quiz-patterns.md`: self-contained examples rewritten in words; new §2d *Concept, not code tracing* (a renderer DLL fallback example). Examples and evals updated (new concept-not-code-tracing graders). Version tag `v1.8.2`.

## 1.8.1 — 2026-12-17
- **The user cannot read the code**: every call, member and state a question's answer depends on is shown or stated with what it does. A call shown without its effect (e.g. `Reset()` with no body, when the answer depends on whether it clears a pointer) is a hidden step and is not allowed.
- **"What if this line is deleted?" questions** show every line on the path that writes, clears or checks the same state: the line itself, other setters/resetters, and the reader. A closure check before sending lists every call and member in the question and confirms its relevant behavior is on screen. Bad-vs-good example added to `quiz-patterns.md`.
- README troubleshooting for a stale install: reinstall over HTTPS, remove old manual copies, and replace an old ZIP on claude.ai. Version tag `v1.8.1`.

## 1.8.0 — 2026-12-17
- **Never ask what was not taught**: the rule above all others. Before any question (stage, side path, sub-quest, tutorial check, easier check, finale), its answer is written privately as 1–4 reasoning steps, and each step must already be in an explanation the user saw in this session. Facts visible only in code, in unseen files or in assumed general knowledge do not count. The finale may use new situations, but only reasoning taught in this run (e.g. the coupon-repository question only after the `lru_cache` sub-quest).
- **Rehearse before asking (Let's try one / 같이 해 보기)**: every stage walks the exact reasoning the question needs once on a sibling case, step by step, to its result; the question then asks a new case. The quest file tracks a `taught` ledger and each question's `relies-on` and `rehearsal`.
- **Concept check replaces the level test**: instead of quizzing before teaching, the user picks the prerequisite concepts they already know from a list with one-line meanings. Unpicked concepts are taught right before the stage that needs them; the level comes from the warm-up and the picks.
- **Code first, analogies as seasoning**: explanations, stage names, the map and the parcel use the code's real names. An analogy is optional, one sentence after the technical point, only for a concept new to the user; none at level 3. No more analogy worlds that stand in for the code. New commands `analogy more` / `analogy off`.
- Examples rewritten code-first with rehearsals (and a sub-quest that now shows the `404` lookup it asks about); demos, READMEs, locales (concept check, Let's try one, analogy commands) and evals updated; new graders for taught-before-asked and technical stage names. Version tag `v1.8.0`.

## 1.7.0 — 2026-12-09
- **Whole repo = onboarding course**: a request to understand a whole repository now runs like a team onboarding a new colleague: CH 1 overview and structure map (what it does, domain terms, modules and dependency arrows, where things live) → flow chapters the user picks from Nyangi's recommendations (trigger, modules, reason; recommended first) → CH R common rules and the first task → finale (explain the whole system back, apply it). A single feature, snippet or a few files stays a flow quest. New reference `onboarding.md`.
- **Chapter clear**: every chapter ends with a three-line recap, an automatic save and the next choices.
- **Onboarding pack**: structure map (`map.md`), glossary (`glossary.md`) and first-task checklist (`first-task.md`), filled in as the course goes (in `.review-nyangi/onboarding/<repo>/` with file tools, printed in the clear report otherwise), with an offer to copy them to `docs/onboarding/` for the team.
- **Explanation leads, code follows**: 2–3 short excerpts per stage (4–8 lines at levels 1–2), each introduced and explained in words; no walls of marked-up code, no separate analogy ↔ code list.
- **Meaning, not mechanical tracing**: thinking questions ask why, which part is responsible, and what would happen; never computing values by following indices through sample data (`quiz-patterns.md` §2c).
- **Version tag**: the first message shows `v1.7.0` at the end of the recon line, so a stale install is easy to spot. README explains how to check the installed version and that an old manual copy in `~/.claude/skills/` does not update and can be picked instead of the plugin.
- Locales gained course labels; quest engine gained chapters and writer tasks W7 (flow chapter) and W8 (pack); examples, demos, READMEs updated; new evals `ko-onboarding-first-turn` and `ko-onboarding-pick-flow`; the Japanese repo eval is now an onboarding first turn.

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
