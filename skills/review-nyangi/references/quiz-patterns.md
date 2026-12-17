# Thinking questions, re-explanations and branches

Use this when writing a stage's thinking question. The questions are not a test: they make the user think, and the reply tells Nyangi what landed. A good question has one property: **a right answer means the stage's key point landed, and each wrong answer shows which misunderstanding to explain.** Everything the user needs is on screen; never ask them to open, search or run anything.

Write questions in the session language (see the locale file). Examples below are in English; translate them, never the code inside them.

Knowledge quests (mode D) use everything here plus the extra question types, concept-check pattern and finale templates in `knowledge-quests.md` §5.

## Contents
1. Private notes before asking
2. Question types
2b. Self-contained questions: bad vs good
2c. Meaning, not mechanical tracing: bad vs good
2d. Concept, not code tracing: bad vs good
3. Designing wrong options
4. Judging short answers
5. Not understood → re-explanation example
6. Branches
7. Concept checklists per stack
8. Finale templates

---

## 1. Private notes before asking

Decide this before printing the question (never shown to the user):

```
key point: the one thing this stage must leave behind
answer: C
relies on: 1) the handler runs only after the model is built (taught: STAGE 1 explanation, 2nd paragraph)
           2) a failed Field rule returns 422 (taught: STAGE 1 explanation + takeaway)
rehearsal: the "Let's try one" example walks quantity 25 → le=20 fails → 422, handler never runs
           (the question then asks quantity 0)
option A → misunderstanding: "validation happens in the service layer" (lost the thread)
option B → misunderstanding: "await blocks the thread" (missing async prerequisite)
option D → misunderstanding: "the return value goes straight out as the response" (missed detail)
re-explain: the same point from another side, in smaller steps, with the code commented line by line,
            aimed at the most likely misunderstanding
easier check: a new small case on the same point (not the same question), two or four options
branches: deeper "…" · sideways "…" · next STAGE n+1
```

## 2. Question types

| Type | When | Template |
|---|---|---|
| Multiple choice | Default for Levels 1–2. Best for diagnosis | "What does the parcel look like when it leaves STAGE 3?" A–D |
| Short answer | Recall one name or value | "Which function actually subtracts the discount?" |
| Prediction | Run the flow in your head (Level 3 favorite) | "What response comes back for `quantity=0`?" |
| Ordering | Stages with several steps | "Put these in execution order: ㉠ save ㉡ validate ㉢ discount" |
| What if deleted? | Meaning of a guard or side effect | "If line 42 were deleted, what bug appears?" |
| Why this design? | Design intent (Level 3) | "Why does `OrderService` receive `repo` instead of calling the DB directly?" |

**Never ask what was not taught.** If a step in `relies on` has no sentence the user has seen, teach it in the explanation first, or ask a different question. Facts that are only visible in the code excerpt (a line the explanation never talked about), in a file the user never saw, or in general knowledge you assume they have, do not count as taught.

**Always**
- Put the code the question is about inside the question (3–12 lines, `path:lines`), even if it was shown above.
- One question per message, and nothing else to do in that message (branches come after the reply).
- The explanation above it already stated the rule the answer depends on.

**Avoid**
- Memorizing line numbers or variable names ("What is the variable on line 42 called?")
- Questions answerable by common sense without reading the code
- Options where two can be read as correct
- Double negatives ("Which is not untrue?")
- Tasks outside the conversation: "find where X is called", "open file Y", "run the tests and tell me". Show it instead and ask about it.

## 2b. Self-contained questions: bad vs good

**Bad** (names things the user cannot see):
> In the base class, `OnPaint` calls `RenderDirect`. If the object is a `CPipeWnd`, which one runs?

Nothing on screen says what `CPipeWnd` is, that it derives from the base, or that `RenderDirect` is `virtual`.

**Good** (the facts in words, plus one tiny excerpt):
> `CPipeWnd` derives from `CBaseWnd`. `RenderDirect` is `virtual` in `CBaseWnd` and overridden in `CPipeWnd`. `CBaseWnd::OnPaint()` calls `RenderDirect()`, and the window on screen is a `CPipeWnd`.
```cpp
// PipeWnd.h:8-10
class CPipeWnd : public CBaseWnd {
    bool RenderDirect(CDC* pDC) override;    // virtual in CBaseWnd
};
```
> When `CBaseWnd::OnPaint()` runs for this window, which `RenderDirect` is executed?
> A. `CBaseWnd::RenderDirect` · B. `CPipeWnd::RenderDirect` · C. both, base first · D. compile error

Pick-list `question` (it must still be answerable if everything above it is folded away):
`CPipeWnd : public CBaseWnd · RenderDirect is virtual in CBaseWnd, overridden in CPipeWnd · CBaseWnd::OnPaint() calls RenderDirect() on a CPipeWnd object. Which RenderDirect runs?`
Options: `label` `A`–`D`, `description` the option text word for word (`CBaseWnd::RenderDirect`, `CPipeWnd::RenderDirect`, …), nothing else.

**Bad** (a call whose effect decides the answer is not shown):
```cpp
// View.cpp:376-377
design->m_grid.m_pSource = NULL;   // ← what if this line is deleted?
design->m_grid.Reset();
// Design.cpp:195-210 (trimmed)
CGrid* CDesign::GetGrid(BOOL bAutoBuild) {
    if (bAutoBuild && m_grid.m_pSource == NULL) { /* rebuild from the current points */ }
    return &m_grid;
}
```
> After importing a new point file, the user shows the grid. What happens without the marked line?

The answer depends entirely on whether `Reset()` also sets `m_pSource` to `NULL`, and `Reset()` is a name with no body. The user cannot open the file to check.

**Good**: the explanation states the whole state path in words, rehearses, then asks:
- Explanation: "`GetGrid` rebuilds only when `m_pSource` is `NULL`; otherwise it returns the grid it already has. Three places touch `m_pSource`: importing a file sets it to `NULL`, `Reset()` only empties the cells and leaves `m_pSource` alone, and `GetGrid` checks it."
- Let's try one: "Opening a project calls `Reset()` but leaves `m_pSource` set → `GetGrid` sees a non-NULL source → no rebuild → the old surface is used."
- Question (facts repeated in two lines, one 2-line excerpt): "Without the marked line, the user imports new points and shows the grid. What do they see?" Answer from the concept: `m_pSource` stays set, so no rebuild; the grid whose cells `Reset()` emptied comes back, and the new points never make it in.

Checklist before sending any question:
- Every class, function, field or file the question names is explained on screen, in words or in the one short excerpt.
- Every number, ID or constant is named and explained (`ID_FILE_SAVE = 2001`, the Save command's ID), never a bare `2001`.
- The rule the answer depends on (an order, a stop condition, a default) was stated in the explanation before the question.
- The keywords that decide the answer are visible (`virtual`, `override`, `await`, `static`, `const`, `Field(gt=0)`, the `prefix=`…).
- The object's real type, the input value or the state the question assumes is stated.
- At most one excerpt of 5 lines or fewer; everything else is stated in words.

## 2c. Meaning, not mechanical tracing: bad vs good

A question that can be answered by following numbers through sample data (indices into arrays, offsets, loop counters) checks whether the user can do bookkeeping, not whether they understand the code. Someone can get it right and still not know why the code exists, or get it wrong from one misread digit while understanding everything. Ask about what the code means instead.

**Bad**: a stage dumps four marked-up excerpts about generating a surface through an external program, then asks:
```cpp
// what Z values go into p[0], p[1], p[2] for triangle 0?
TRIANGLE t = geo->m_tris[i];
long idx[] = {t.v1, t.v2, t.v3};
POINT3 v = geo->m_pts[idx[j]];
m_pts  [0] (0,0,5.0) [1] (10,0,6.0) [2] (10,10,7.0) [3] (0,10,8.0)
m_tris [0] v1=3, v2=0, v3=2
```
Getting `8.0, 5.0, 7.0` takes three lookups and no understanding of triangulation, the external process or why triangles hold indices.

**Good** (after an explanation that a triangle stores three point **numbers**, not three coordinates, and why):
- "Triangles keep `v1, v2, v3` as numbers that point into `m_pts` instead of copying the coordinates. What does that buy when the user drags one survey point to a new height?" (A. every triangle using that point follows automatically ← answer; B. nothing, the triangles must be rebuilt by hand; C. only the first triangle changes; D. the file must be reloaded)
- "The app waits for the external program to finish before reading its output files. What would the user see if it did not wait?"
- "Why does the app hand the work to a separate program instead of calling a function?" (short answer, judged for the idea: the algorithm lives in a separate tool, isolation, reuse)

A prediction question is fine when the prediction is about behavior the explanation taught ("if this check fails, does the function run?"), not about arithmetic on sample data.

## 2d. Concept, not code tracing: bad vs good

Even when every fact is on screen, a question that hands over six code excerpts and asks "what happens?" turns into code reading: the user has to follow the call chain line by line. That checks patience, not understanding. Teach the chain as a concept in the explanation, then ask about the idea.

**Bad**: the question block stacks the startup code, the DLL loader, the paint handler, the render function, the failure handler and the message handler (`#define`s, `LoadLibraryExW`, `GetProcAddress`, `PostMessage`, …) and asks:
> Someone deletes `Render.dll` from the program folder and starts `App.exe`. What does the user see?

The answer is right there, but only for someone willing to trace eight snippets in order.

**Good**: the stage explanation teaches the mechanism as a numbered flow in words, with the code walk supporting it:
1. At startup the drawing mode is set to Vulkan. Nobody checks whether the DLL exists.
2. The first time something is drawn, the app tries to load `Render.dll`; if it is missing, the Vulkan path cannot draw.
3. A Vulkan attempt that cannot draw is marked as failed.
4. On failure the app switches the drawing mode to GDI, shows a warning ("Vulkan drawing failed, switched to GDI") and redraws with GDI.

**Let's try one**: "The DLL exists but the graphics driver is too old, so Vulkan setup fails → marked as failed (3) → switch to GDI, warning, redraw (4). The user sees one warning, then the drawing in GDI."

**Question** (concept, facts in one line, no code):
> This app tries Vulkan first and falls back to GDI on any failure. If `Render.dll` is deleted, what does the user see when the program starts?
> A. The program does not start · B. A warning once, then the drawing in GDI ← answer · C. A blank window forever · D. Nothing changes, Vulkan works anyway

Other concept questions for the same stage: "Why can the app skip checking for the DLL at startup?" (because a failure falls back to GDI) · "Which part decides between Vulkan and GDI on each paint?" (the drawing mode, switched by the failure handler).

## 3. Designing wrong options

Each wrong option should stand for **one concrete misunderstanding**, so the chosen option tells Nyangi what to explain.

Common misconceptions to draw from:

| Concept | Typical misconceptions |
|---|---|
| async/await | await stops the whole thread / an async function runs on another thread / calling without await still gives the result |
| Value vs reference | changing an object passed to a function leaves the original untouched / copying also copies nested lists |
| DI | the service creates its dependencies with `new` / the container always creates a fresh instance on every call |
| Middleware / filters | registration order does not matter / they never run on the response path |
| ORM | `save` writes to the DB immediately (before commit) / a lazy-loaded property is already in memory |
| Validation | type hints alone validate at runtime / the handler still runs after validation fails |
| Events / callbacks | the handler runs at registration time / only one handler can receive an event |
| MFC messages | messages missing from the map vanish (they fall through to default handling) / when the view and the frame both map a command, both run / `SendMessage` and `PostMessage` are the same |
| WPF MVVM | the ViewModel touches View controls directly / the screen updates without `INotifyPropertyChanged` |
| React state | the value changes right after `setState` / children never re-render when the parent's state changes |
| Exceptions | any exception kills the program / `finally` runs only when nothing was thrown |

## 4. Judging short answers

- Accept synonyms and other phrasings ("validation" = "input check" = the locale's word for it).
- Ignore case and underscore differences in function names. If the user names a similar but different function, ask what that function does before judging.
- If the user describes the concept without the exact name, that is correct when the key point is there; give the exact name in the explanation.
- Half the answer → partly understood → fill in the missing piece (SKILL.md [6]).
- Answers in a different language from the session (e.g. English terms in a Korean session) are fine.

## 5. Not understood → re-explanation example

**Stage**: a FastAPI route receives `OrderService` and processes the order
**Question**: "In `service: OrderService = Depends(get_order_service)`, who creates the `OrderService` object?"
- A. The route function calls `OrderService()` itself
- B. FastAPI calls `get_order_service` and passes in what it returns ← answer
- C. Python creates it automatically from the type hint
- D. It is created once at startup and stored in a global

| Reply | What it shows | Response |
|---|---|---|
| B with a sound reason | Understood | `✅` why + branches |
| B, "just guessed" | Not understood yet | `🔄` re-explain the `Depends` request slip, easier check |
| A | Thinks dependencies are created by hand | `🔄` re-explain: nobody in `create_order` calls `OrderService()`; the request slip; easier check. Still lost → DI tutorial |
| C | Thinks type hints do something at runtime | `🔄` re-explain: the hint is a label, `= Depends(...)` is what acts; easier check on "which part of this line makes the object" |
| D | Missed that it runs per request | `✅`/`🔄` one line on when `get_order_service` runs, then branches |

The re-explanation names the misunderstanding kindly ("it looks like the type hint seemed to create it"), explains from another side, and the easier check uses a new small case, never the same question again.

## 6. Branches

After an understood reply, offer 2–4 places to go. Good branch candidates come from recon:
- **Deeper**: a mechanism the stage used but did not open ("how `lru_cache` keeps one repository", "what `Field(gt=0)` turns into").
- **Sideways**: who calls this, where a value comes from, what happens on failure, a related setting.
- **Next**: the next stage, always present.
Name them concretely ("what happens when the coupon is missing"), not generically ("more details").

## 7. Concept checklists per stack

The concept check asks nothing the user was not taught: it lists the prerequisites the target code **actually uses**, each with a one-line meaning, and the user picks the ones they already know. Pick 3–6 per quest from what recon found. Examples of entries:

**Python web (FastAPI / Django / Flask)**
- Layered structure (router → service → repository): each layer has one job, so one can change without shaking the others
- `async` / `await`: a function pauses at `await` and lets other requests run until the result arrives
- Request models (Pydantic): incoming JSON is checked against a model before your function runs
- Dependency injection (`Depends`): the framework builds what a function needs and passes it in

**C# / .NET (ASP.NET Core, WPF)**
- DI container (`AddScoped`, `AddSingleton`): registered services are created and handed to constructors
- `Task` / `async`: work that finishes later; `await` waits without blocking the thread
- Data binding (WPF): the screen shows a property and updates when it raises `PropertyChanged`
- Commands (`ICommand`): a button runs a method on the view model instead of a click handler

**JS / TS (React, Node)**
- Component state and re-render: changing state redraws the component
- Promises and `await`
- Middleware chain (Express): each function handles the request or passes it on with `next()`

**C++ (MFC / Win32)**
- Message map (`ON_COMMAND`, `ON_MESSAGE`): which function runs for which message or command ID
- Command routing: a command looks for a handler in view → document → frame → app
- Doc/View: the document holds the data, the view draws it
- `PostMessage` vs `SendMessage`: queue it and return, or call and wait

**Java / Kotlin (Spring, Android)**
- `@Transactional`: the method's database work commits or rolls back together
- Coroutines (`suspend`): a function that can pause without blocking a thread
- Bean validation (`@Valid`): request objects are checked before the handler runs

## 8. Finale templates

- **Explain it back**: "Explain to Nyangi how the order slip gets from the request to the receipt." Show the stage names as anchors. Respond with what they got right and the 1–3 gaps, each with its code line.
- **Rebuild the flow**: "List the functions the parcel passes from entry to exit, in order." (show the candidate function names on screen)
- **Change scenario**: "To add a `memo` field to orders, which files must change? (choose all)"
- **Failure trace**: "If the coupon store is down, what response does the user get, and where is that decided?"
- **Be the reviewer** (mode B): "If you left only one comment on this PR, which line and what would you say?" A good answer gives a reason (which input causes which problem); a different but sound point than yours counts too.
- **Answer your own question** (mode C and the sub-quest goal): "Now answer your original question 「…」 yourself!"
