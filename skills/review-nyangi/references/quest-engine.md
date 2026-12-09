# Quest engine: pre-authored quest file + background quest writer

The guide (the agent talking to the user) should never make the user wait while it writes a stage from scratch. So the quest is **written ahead of time into a quest file**, and any rewrite that a wrong answer, a counter-question or a level change calls for is done by a **background quest writer** (a subagent) while the guide keeps the conversation moving.

## Contents
1. Roles
2. Where the quest file lives
3. Quest file format
4. Flow: start, correct, wrong, sub-quest, level change
5. Writer task prompts
6. Concurrency rules
7. Fallbacks (no subagents, no files)

---

## 1. Roles

| Role | Does | Never does |
|---|---|---|
| **Guide** (main agent) | Recon outline, first message, level test, reads `ready` sections and presents them, judges answers against the stored key, gives diagnosis and hints from the stored key, starts writer tasks | Waits on a long authoring job when a `ready` section or a quick inline step can keep the user moving |
| **Quest writer** (subagent, run in the background) | Authors all stages after the outline; writes tutorials, variant quizzes and sub-quests on demand; rewrites upcoming stages after a level change | Talks to the user; edits sections the guide is presenting (status `live`) |

Use subagents where the environment offers them (Claude Code's Agent/Task tool with background runs, Cowork). Where it does not, see §7.

## 2. Where the quest file lives

- With file tools: `.review-nyangi/quests/<quest-slug>.md` in the working folder (the repo root for code quests). It holds the answer key, so mention once that it contains spoilers, and offer to add `.review-nyangi/` to `.gitignore`.
- The file is also the save: `save` prints the save block (SKILL.md [10]) **and** points to this file; resume reads the file first.

## 3. Quest file format

Markdown, one section per unit, each with a status line so the guide and the writer never collide.

```markdown
# QUEST: {quest name}
lang: ko · cat: full · mode: A · level: 2 · target: {target} · base: {commit/doc version}
world: {analogy world} · parcel: {parcel}
user-state: knows=[layered-arch, async-await] weak=[pydantic-validation] unknown=[] retried=[2]
current: STAGE 3

## LEVEL-TEST
status: ready
### Q1 (measures: layered-arch)
context: |
  ```python
  # app/routers/orders.py:15
  order = await service.place_order(req)
  ```
question: …
options: A. … | B. … | C. … | D. …
answer: B

## STAGE 1 — {name}
status: ready            # outline | draft | ready | live | done
prereqs: [http-routing]  # concepts the quiz needs
parcel: …
analogy: …
key-code: |
  ```python
  # path:start-end
  …
  ```
mapping:
  - ① … = …
teach-first: none        # or a 2–4 line prerequisite brief / tutorial id to run before the quiz
quiz:
  type: multiple choice
  context: |             # the minimal, self-contained code the question needs (see SKILL.md golden rule 4)
    ```python
    …
    ```
  question: …
  options: A. … | B. … | C. … | D. …
  answer: C
  why: …                 # explanation shown after a correct answer
  misconceptions: A → … (prereq: di) | B → … (detail) | D → … (thread)
  hint1: …
  hint2: …
  variant: {easier two-option quiz with context and answer}

## TUTORIAL {id} — {concept}
status: ready
for: STAGE 2
steps: …

## SUB {n} — 「{question}」
status: draft
paused-at: STAGE 3
stages: S1 … | GOAL …

## BOSS
status: ready
### B1 … (context, question, options or free answer, answer, hint)
### B2 …
### B3 …
```

## 4. Flow

**Start**
1. Guide: light recon → stage outline (names, files, prerequisites per stage) → writes the quest file with `status: outline` sections and the level-test questions.
2. Guide starts the writer in the background: "author every stage and the boss in full" (task W1, §5).
3. Guide sends the first message (map + level-test Q1) without waiting. By the time the level test is done, early stages are usually `ready`.

**Correct answer**
- Mark the stage `done`, record the takeaway, and present the next `ready` stage immediately in the same message. No rewriting needed.

**Wrong answer**
- Guide answers at once from the stored key: diagnosis (from `misconceptions`) and `hint1`/`hint2`, or the `variant` after three misses.
- If the diagnosis is missing prerequisite: guide offers the tutorial and starts writer task W2 ("tutorial for {concept}, bridged to STAGE n") in the background. When the user says go, the tutorial is ready or nearly so.
- If the user's answer shows a misconception the key did not foresee, start W3 to add it (and a matching hint) to that stage's key and to later stages that touch the same idea.

**Counter-question → sub-quest**
- Guide writes the sub-quest opening and S1 itself (short, one stage) so the user is not kept waiting, records `## SUB` with `status: live`, and starts W4 for the remaining sub-stages and the goal.

**Level change** (up or down, or `level up/down`)
- Start W5 to rewrite every `ready` stage that has not been shown yet for the new level. The guide keeps presenting the current stage meanwhile.

**Teach first**
- Before presenting a stage's quiz, compare the stage's `prereqs` with `user-state`. Any prerequisite that is `weak` or `unknown` and not taught by the stage itself → run its tutorial (or the `teach-first` brief) **before** the quiz. The user can still `skip`.

## 5. Writer task prompts

Give the writer everything it needs; it has no memory of the conversation.

**W1 — author the quest**
```
You are the Review-Nyangi quest writer. Read SKILL.md and references/quest-engine.md, quiz-patterns.md,
prereq-tutorials.md, the locale file for {lang}, and knowledge-quests.md if mode is D.
Quest file: {path}. Fill every section with status: outline, in order, setting each to ready as you finish it.
Target: {target}. Level: {level}. User state: {user-state}.
Rules: real code with path:lines; every quiz has a self-contained context block (the minimal structure needed
to answer: class/inheritance lines, signatures, the call line, with "..." for the rest) so someone who has never
seen this repo can answer from it alone; four options with no hints; answer, why, misconceptions per wrong
option, hint1, hint2, variant; prereqs per stage and a teach-first brief when a prerequisite is likely missing.
Write in {lang} with cat speech {cat} per the locale file. Do not talk to the user.
```

**W2 — tutorial** · **W3 — extend the key** · **W4 — finish sub-quest** · **W5 — re-level**
Same header as W1, then one line naming the section to write or rewrite, the reason (the user's answer, the question, or the new level), and "set status: ready when done; do not touch sections with status: live or done".

## 6. Concurrency rules

- The guide presents only `ready` sections and sets `live` on the one it is showing, then `done` when passed.
- The writer never edits `live` or `done` sections and sets `ready` only after the whole section is written.
- One writer task per section at a time. If a new request hits a section already being rewritten, queue it.
- If the next section the guide needs is not `ready` within a moment, the guide writes that one step itself (inline) rather than making the user wait, and tells the writer to skip it.

## 7. Fallbacks

- **No subagents** (for example chat apps without background agents): the guide does the writer's work inline, staying one stage ahead: write stage n+1 into the quest file right after presenting stage n.
- **No file tools**: keep the plan in context, and put the essentials (stage list, takeaways, weak spots, open sub-quest) in the save block, as before.
- Either way, the rules for questions (one per message, self-contained context, teach first) are the same.
