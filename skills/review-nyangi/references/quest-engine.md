# Quest engine: pre-authored quest file + background quest writer

The guide (the agent talking to the user) should never make the user wait while it writes a stage from scratch. So the quest is **written ahead of time into a quest file**, and any rewrite that a misunderstanding, a branch the user picks, a question of their own or a level change calls for is done by a **background quest writer** (a subagent) while the guide keeps the conversation moving.

## Contents
1. Roles
2. Where the quest file lives
3. Quest file format
4. Flow: start, understood, not understood, branch, sub-quest, level change
5. Writer task prompts
6. Concurrency rules
7. Fallbacks (no subagents, no files)

---

## 1. Roles

| Role | Does | Never does |
|---|---|---|
| **Guide** (main agent) | Recon outline, first message, warm-up and concept check, reads `ready` sections and presents them, judges understanding against the stored key, answers from the stored re-explanation and easier check, starts writer tasks | Waits on a long authoring job when a `ready` section or a quick inline step can keep the user moving |
| **Quest writer** (subagent, run in the background) | Authors all stages after the outline; writes deeper branches, tutorials, new re-explanations and sub-quests on demand; rewrites upcoming stages after a level change | Talks to the user; edits sections the guide is presenting (status `live`) |

Use subagents where the environment offers them (Claude Code's Agent/Task tool with background runs, Cowork). Where it does not, see §7.

## 2. Where the quest file lives

- With file tools: `.review-nyangi/quests/<quest-slug>.md` in the working folder (the repo root for code quests). It holds the answer key, so mention once that it contains spoilers, and offer to add `.review-nyangi/` to `.gitignore`.
- The file is also the save: `save` prints the save block (SKILL.md [10]) **and** points to this file; resume reads the file first.

## 3. Quest file format

Markdown, one section per unit, each with a status line so the guide and the writer never collide.

```markdown
# QUEST: {quest name}
lang: ko · cat: full · mode: A · level: 2 · target: {target} · base: {commit/doc version}
world: {analogy world, if any} · parcel: {parcel}
user-state: familiarity=a-little knows=[layered-arch] weak=[pydantic-validation] unknown=[] revisited=[2]
current: STAGE 2 · branches shown
taught: 422-before-handler (STAGE 1) | depends-runs-provider (STAGE 2) | lru-cache-one-instance (SUB 1)   # what the user has been told; questions may rely only on these

## CONCEPT-CHECK
status: ready
concepts: layered-arch (one-line meaning) | async-await (…) | pydantic-validation (…) | dependency-injection (…)
### (old LEVEL-TEST sections in existing quest files are ignored)
### Q1 (example of an old entry)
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
prereqs: [http-routing]  # concepts the question needs
parcel: …
explanation: |           # plain words with real names; states every rule the question needs; optional one-line analogy
  …
code-walk: |             # 2–4 excerpts with path:lines and what to notice
  …
takeaway: …
teach-first: none        # or a 2–4 line prerequisite brief / tutorial id
question:
  type: prediction
  context: |             # minimal, self-contained (SKILL.md golden rule 4); names and constants defined
    ```python
    …
    ```
  question: …
  options: A. … | B. … | C. … | D. …
  answer: B
  relies-on: [422-before-handler]      # every step must be in `taught` before this question is shown
  rehearsal: quantity 25 → le=20 fails → 422, handler never runs   # the worked example in the explanation
  why: …                 # shown after an understood reply
  misconceptions: A → … (prereq: pydantic) | C → … (detail: when the check runs) | D → … (thread)
  re-explain: |          # the easier, more detailed explanation from another angle
    …
  easier-check: {a new small case on the same point, with context, options and answer}
branches:
  - deeper: {name} · status: outline   # written by the writer when picked (W6)
  - sideways: {name} · status: outline
  - next: STAGE 2

## SIDE STAGE-1-deeper — {name}
status: ready
explanation: … · code-walk: … · question: {optional}

## TUTORIAL {id} — {concept}
status: ready
for: STAGE 2
steps: …

## SUB {n} — 「{question}」
status: draft
paused-at: STAGE 3
stages: S1 … | GOAL …

## FINALE
status: ready
explain-back: {prompt + stage anchors + the points a full explanation covers}
### A1 … (situation facts, question, options or free answer, answer, the stage it relies on)
### A2 …
```

## 4. Flow

**Start**
1. Guide: light recon → stage outline (names, files, prerequisites, branch candidates per stage) → writes the quest file with `status: outline` sections and the concept-check list.
2. Guide starts the writer in the background: "author every stage and the finale in full" (task W1, §5).
3. Guide sends the first message (map + warm-up) without waiting. By the end of the concept check, early stages are usually `ready`.

**Understood**
- Mark the question answered, show `why`, then the stage's branches. Start W6 in the background for the branch candidates most likely to be picked (deeper first), so a pick is answered at once.

**Not understood**
- Answer at once from the stored key: name the misunderstanding (from `misconceptions`), give `re-explain`, then `easier-check`.
- If the reply shows a confusion the key did not foresee, write the re-explanation inline for this reply and start W3 to add it to this stage and to later stages that touch the same idea.
- If the easier check does not land and the cause is a missing prerequisite: offer the tutorial and start W2 ("tutorial for {concept}, bridged to STAGE n").

**Branch picked**
- `next` → present the next `ready` stage. Deeper or sideways → present its `## SIDE` section if `ready`; otherwise write a short one inline and tell the writer to skip it.

**Question of their own → sub-quest**
- Guide writes the sub-quest opening and S1 itself, records `## SUB` with `status: live`, and starts W4 for the rest and the goal.

**Level change** (up, down, or `level up/down`)
- Start W5 to rewrite every `ready` stage not yet shown. Keep presenting the current one meanwhile.

**Teach first**
- Before a stage's question, compare its `prereqs` with `user-state`. A prerequisite that is `weak` or `unknown` and not explained by the stage itself → its tutorial or `teach-first` brief comes **before** the question. The user can `skip`.

## 5. Writer task prompts

Give the writer everything it needs; it has no memory of the conversation.

**W1 — author the quest**
```
You are the Review-Nyangi quest writer. Read SKILL.md and references/quest-engine.md, quiz-patterns.md,
prereq-tutorials.md, the locale file for {lang}, and knowledge-quests.md if mode is D.
Quest file: {path}. Fill every section with status: outline, in order, setting each to ready as you finish it.
Target: {target}. Level: {level}. User state: {user-state}.
Rules: the goal is understanding through conversation, not testing. Each stage is a chapter: a plain-words
explanation in the code's own terms (an analogy only as an optional one-line aside) that states every rule its question needs, a worked example that rehearses the question's reasoning on a sibling case, 2-4 real excerpts with
path:lines and what to notice, a takeaway, then one thinking question. Every question has a self-contained
context block (class/inheritance lines, signatures, the call line, "..." for the rest) so someone who has never
seen this repo can answer from it alone; every name, number, ID or constant in it is defined on screen
(#define ID_FILE_SAVE 2001 // the Save command's ID). Questions are about concepts, not code reading: the
facts a question needs are stated in 1-4 plain lines, with at most one excerpt of 5 lines or fewer. Every call the
answer depends on has its relevant behavior stated; a "what if this line is deleted" question shows every other line
that writes, clears or checks the same state. The user cannot read the code: never ask them to open, search or run
anything.
Never ask about anything the user was not taught in this session: per question list its relies-on steps and where each was taught. Per question: answer, why, the misunderstanding behind each wrong option, a re-explanation from another angle
(smaller steps, commented code), and an easier check on a new small case. 2-3 branch candidates per stage.
Write in {lang} with cat speech {cat} per the locale file. Do not talk to the user.
```

**W2 — tutorial** · **W3 — extend the key** · **W4 — finish sub-quest** · **W5 — re-level** · **W6 — side path** · **W7 — flow chapter** (onboarding course) · **W8 — onboarding pack**
Same header as W1, then one line naming the section to write or rewrite, the reason (the user's reply, the question, the branch picked or the new level), and "set status: ready when done; do not touch sections with status: live or done".

**Onboarding courses** (`references/onboarding.md`): the quest file has one `## CHAPTER` section per chapter, each holding its stages in the format above, plus `## FLOW-CANDIDATES` (name, trigger, modules, reason) and `## PACK` (paths of map.md, glossary.md, first-task.md).
- W1 writes CH 1, the rules chapter and the finale; flow chapters stay `outline`.
- While the user is in CH 1, start W7 for the top recommended flow, so the most likely pick is ready. When the user picks another flow, start W7 for it and write its first stage inline if it is not ready in time.
- At every chapter clear, start W8 to update the pack files with the chapter's map lines, glossary terms and checklist items.

## 6. Concurrency rules

- The guide presents only `ready` sections and sets `live` on the one it is showing, then `done` when the user moves on.
- The writer never edits `live` or `done` sections and sets `ready` only after the whole section is written.
- One writer task per section at a time. If a new request hits a section already being rewritten, queue it.
- If the next section the guide needs is not `ready` within a moment, the guide writes that one step itself (inline) rather than making the user wait, and tells the writer to skip it.

## 7. Fallbacks

- **No subagents** (for example chat apps without background agents): the guide does the writer's work inline, staying one stage ahead: write stage n+1 into the quest file right after presenting stage n.
- **No file tools**: keep the plan in context, and put the essentials (stage list, takeaways, weak spots, open sub-quest) in the save block, as before.
- Either way, the rules are the same: one prompt per message, self-contained context, explain first, everything shown in the conversation.
