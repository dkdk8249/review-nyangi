# Onboarding course (mode A: a whole repository)

Read this before the first message when the user wants to understand a whole repository ("how does this project work?", "onboard me", "explain this codebase"). It turns the quest into a course a team would give a new colleague: first the big picture, then the main features one by one, then the house rules and how to start working. Everything in SKILL.md still applies inside each chapter: explain first, real code in short excerpts, one thinking question, re-explain when it does not land, branches, sub-quests, one emoji per block, delivery rules.

A named feature ("how does the calculate button work?"), a snippet or a few files is not a course: run a single **flow quest** (SKILL.md [1]–[9]) instead.

## Contents
1. Course shape
2. Recon for a course
3. First message: course map + warm-up
4. Chapter 1: overview and structure map
5. Picking the next flow
6. Flow chapters
7. Rules chapter: common rules and your first task
8. Chapter clear and auto-save
9. Finale and the onboarding pack
10. Save block fields

## 1. Course shape

```
[warm-up + concept check]
CH 1  Overview and structure map        2–3 stages
      → Nyangi recommends 3–5 flows, the user picks one
CH 2  Flow: {picked flow}               2–4 stages (a flow quest)
      → pick the next flow, or go to the rules chapter
CH 3… Flow: {next pick}                 (as many as the user wants; 2–3 is typical)
CH R  Common rules and your first task  2–3 stages
FINALE explain the whole system back → apply → clear report + onboarding pack
```

- Chapters are the course's days. Each ends with a short recap, an automatic save and a choice of what comes next (§8), so the course can stretch over several sessions.
- The user can jump: `map` shows the course map, and from any chapter clear they can go to another flow, to the rules chapter, or to the finale.
- Stage numbering restarts in every chapter (`CH 2 · STAGE 1/3`).

## 2. Recon for a course

Wider than a flow quest, still without reading the repo end to end. Gather:
- **What it is**: README, docs, about/help text, product name, the main window or main routes. One sentence: who uses it to do what.
- **Domain terms**: words that recur in class, file and UI names (e.g. pipe, node, junction, surface; order, coupon). Each becomes a glossary entry with its code name.
- **Structure**: solution/workspace files (`*.sln`, `*.csproj`, `CMakeLists.txt`, `package.json` workspaces, `pyproject.toml`), top-level folders, project references and imports → the modules, their roles and which way dependencies point.
- **Entry points and features**: `main`/`App`/`InitInstance`, menu and command resources (`.rc`, `resource.h` IDs, ribbon XML), routes/controllers, CLI commands, UI event handlers → the list of user-facing features.
- **Flow candidates** (3–5): for each, its trigger (menu item, button, route, command), entry function, modules it passes, and why it is worth learning. Good reasons: the program's core job, touches the most modules, where changes happen most (`git log --name-only` hot spots when git is available), what the user said they will work on.
- **House rules**: base classes many classes derive from, shared utilities, error handling and logging style, threading/UI rules, naming and file conventions, configuration and resources, tests if any.

## 3. First message: course map + warm-up

````
> 🐾 {Greeting}. Today we tour `{repo}` the way a team onboards a new colleague.

📍 {Course map} 「{course name}」
{Recon}: {stack} · {projects/modules count} · {one sentence: what the program does and for whom}
CH 1. {Overview and structure map}: {what it does, the modules and how they connect}
CH 2+. {Flow} × {2–3}: {Nyangi recommends candidates after CH 1, you pick}
CH R. {Common rules and your first task}: {house rules, where to start a change}
{Finale}: {explain it back, apply it} · {You keep}: {structure map, glossary, first-task checklist}
{Commands}: … · {ask anything anytime}

❓ {Warm-up}
{how familiar are you with this stack (and this domain)?}
1. … 2. … 3. … 4. …
````

Do not list the flow candidates yet: they are offered with reasons after the user has seen the structure map. Then the concept check as in SKILL.md [2], then CH 1.

## 4. Chapter 1: overview and structure map

Two or three stages, each in the normal stage layout (explanation → short code → takeaway → one thinking question).

**STAGE 1 · What this program does**
- Explain in plain words: who uses it, for what, the 3–6 main features, and the domain terms that will come up (each once, with its code name). This is a conversation about the product, not about files.
- Real evidence, short: the menu/command list, the route table or the main window's feature list (`path:lines`), 5–12 lines.
- Rehearse before asking: walk one feature through the explanation ("saving a file goes to the Doc module") before asking about another.
- Thinking question about the product, e.g. "A user wants to {task}. Which of these features do they reach for first, and which module do you expect to handle it?" (the explanation has told them which module does what).

**STAGE 2 · The structure map**
- Show the map as a small diagram (mermaid when the client renders it; otherwise an indented text tree) with 4–8 boxes: modules/projects, their one-line roles and the direction of dependencies. Then explain it with the real module names: what each one does, who is allowed to call whom, and why it is split that way.
- Real evidence: project references or imports that prove an arrow (`*.vcxproj`/`*.csproj` references, `#include`/`using`/`import` lines), 3–8 lines.
- A "where things live" table: folder or project → role → 1–2 key files.
- Rehearse before asking: place one existing feature on the map step by step ("the coupon discount is computed in services because…") before asking where a new one goes.
- Thinking question about the map, e.g. "A new {domain} calculation is needed. In which module would it live, and why there and not in {other}?" or "Can {low-level module} call into {UI module}? What would that break?"

**STAGE 3 (optional) · How one action crosses the layers**
- A bird's-eye pass of one user action through the modules at map level (no deep code): the trigger, which module receives it, which computes, which shows the result. It prepares the flow chapters. Skip it for small repos.

Then the chapter clear (§8) with the flow recommendation (§5).

## 5. Picking the next flow

After CH 1 (and after every flow chapter), recommend flows and let the user choose:

````
🧭 {Pick the next flow}
1. {flow name} · {trigger: menu/button/route} → {modules it passes} · {why: core job / touches most modules / changes most often / what you said you'll work on}
2. …
3. …
4. {Common rules and your first task}   (always offered after at least one flow)
````

- 3–5 candidates from recon, the recommended one first with its reason. Name each by what the user does or sees ("Open a survey file and build the surface"), not by function names.
- A flow already done disappears from the list; a flow the user named themselves goes first.
- If the user names a flow that is not in the list, take it.

## 6. Flow chapters

A flow chapter is a flow quest (SKILL.md [1]–[6]) for the picked flow, in 2–4 stages, at the course's level. Additions:
- The first stage opens by placing the flow on the structure map from CH 1 ("this flow starts in the UI module, calls into Calc, comes back through Doc").
- Explanations lead and code follows: a stage has 2–3 short excerpts (Level 1–2: 4–8 lines each; Level 3: up to 15), each introduced by one sentence saying what to look at and followed by what it means. Prefer one clear excerpt over four marked-up ones.
- New domain terms go into the glossary as they appear.
- Thinking questions ask about meaning (why it is done this way, what part is responsible, what the user would see if it failed), not about computing values from data (see `quiz-patterns.md` §2c).

## 7. Rules chapter: common rules and your first task

Two or three stages.

**STAGE 1 · The house rules**: what everything is built on and the conventions that hold the code together. Pick what the repo actually has: base classes and what deriving from them gives you; shared utilities everyone should reuse; error handling and logging style; threading and UI rules (who may touch the UI, long work off the UI thread); naming, file and resource conventions; configuration; tests. Real code for each rule shown, briefly.

**STAGE 2 · Your first task**: walk through how a change is made here, using a realistic small task drawn from the flows the user learned ("add a new export format", "add a field to the order"): the places to touch in order, what to register where (IDs, routes, DI, resources), how to check it, and the mistakes people make. Then a "where would you look first?" thinking question for a small bug report.

**STAGE 3 (optional) · Reading a bug**: from a symptom to the module, using the map and the flows.

The first-task checklist (§9) is written from this chapter.

## 8. Chapter clear and auto-save

At the end of every chapter, in one message:

````
✅ {CHAPTER} {n} {CLEAR} · 「{chapter name}」
> 🐾 {one line}

📍 {Course map}
CH 1 ✓ · CH 2 ✓ · CH 3 ▶ · CH R · {Finale}
**{This chapter in three lines}**
- …
💾 {Saved} ({quest file path, or "copy the block below to continue later"})

🧭 {Where to next}
1. …
````

- Recap in 3 lines: the key idea of each stage.
- Save automatically: update the quest file when file tools exist; otherwise print the save block (§10) inside the same message. Do not ask first.
- Update the onboarding pack files (§9) with what the chapter added.
- The branches are the next flow candidates (§5), the rules chapter, and the finale when at least one flow and the rules chapter are done.

## 9. Finale and the onboarding pack

**Finale**: as SKILL.md [8], with system-wide questions:
1. Explain it back: "Explain to Nyangi how this program is built and how {flow A} and {flow B} travel through it." Show the module names as anchors.
2. Apply (2–3): a bug report → which module and file first; a new feature → which modules change and what gets registered; the same pattern in a flow the user did not take.
3. Clear report, then the pack.

**The onboarding pack** is built up during the course and handed over at the end. With file tools, write it to `.review-nyangi/onboarding/<repo-slug>/` and keep it updated at each chapter clear; at the end, offer once to copy it into the repo for the team (e.g. `docs/onboarding/`). Without file tools, print each part in the clear report. All in the session language.

`map.md`: the structure map
```
# {repo}: structure map
{one sentence: what the program does and for whom}
## Modules
{mermaid: modules and dependency arrows}
## Where things live
| Folder / project | Role | Key files |
## Flows
### {flow name}
{trigger} → {module: function} → … → {result}   (files with lines)
```

`glossary.md`: the domain words and their code names
```
| Term | In the code | Meaning | First seen |
| Pipe | `CPipe`, `pipe_id` | … | CH 1 · STAGE 1 |
```

`first-task.md`: the first-task checklist
```
# Your first task in {repo}
## Adding a feature
- [ ] {place to change, in order, with what to register}
## Finding a bug
- [ ] {from symptom to module: where to look first}
## House rules to keep
- [ ] {rule} (example: `path:line`)
## Mistakes people make here
- …
```

## 10. Save block fields

The save block (SKILL.md [10]) gains:

```
mode: A
course: onboarding
chapters:
  [x] CH1 {Overview and structure map} | {one-line takeaway}
  [>] CH2 {Flow: name} | stage 2/3
  [ ] CH? {flow candidates: name, name, name}
  [ ] CHR {Common rules and your first task}
  [ ] FINALE
pack: .review-nyangi/onboarding/{repo-slug}/ (map, glossary, first-task)
stages:            # the current chapter's stages
  [x] 1 …
  [>] 2 …
```

On resume, recap the course map and the current chapter, then continue where it stopped. A save block without `course:` is a single flow quest.
