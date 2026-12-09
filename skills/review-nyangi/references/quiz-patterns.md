# Thinking questions, re-explanations and branches

Use this when writing a stage's thinking question. The questions are not a test: they make the user think, and the reply tells Nyangi what landed. A good question has one property: **a right answer means the stage's key point landed, and each wrong answer shows which misunderstanding to explain.** Everything the user needs is on screen; never ask them to open, search or run anything.

Write questions in the session language (see the locale file). Examples below are in English; translate them, never the code inside them.

Knowledge quests (mode D) use everything here plus the extra question types, level-test pattern and finale templates in `knowledge-quests.md` §5.

## Contents
1. Private notes before asking
2. Question types
2b. Self-contained questions: bad vs good
2c. Meaning, not mechanical tracing: bad vs good
3. Designing wrong options
4. Judging short answers
5. Not understood → re-explanation example
6. Branches
7. Sample level tests per stack
8. Finale templates

---

## 1. Private notes before asking

Decide this before printing the question (never shown to the user):

```
key point: the one thing this stage must leave behind
answer: C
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

**Good** (the minimal structure, not whole functions):
```cpp
// BaseWnd.h:12-18 (trimmed)
class CBaseWnd {
public:
    void OnPaint();                          // paint event handler
    virtual bool RenderDirect(CDC* pDC);     // ← virtual in the base
};
// BaseWnd.cpp:40-44 (trimmed)
void CBaseWnd::OnPaint() { ... RenderDirect(&dc); ... }   // ← called from base-class code
// PipeWnd.h:8-11 (trimmed)
class CPipeWnd : public CBaseWnd {
    bool RenderDirect(CDC* pDC) override;    // ← overridden in the derived class
};
// MainFrm.cpp:77
m_pView = new CPipeWnd;                      // ← the object on screen is a CPipeWnd
```
> When `CBaseWnd::OnPaint()` runs for this window, which `RenderDirect` is executed?
> A. `CBaseWnd::RenderDirect` · B. `CPipeWnd::RenderDirect` · C. both, base first · D. compile error

Choice-UI `question` (only after the blocks were delivered verbatim, see SKILL.md "Delivery"; it must still be answerable if everything above it is hidden):
`CPipeWnd : public CBaseWnd · RenderDirect is virtual in CBaseWnd, overridden in CPipeWnd · CBaseWnd::OnPaint() calls RenderDirect() on a CPipeWnd object. Which RenderDirect runs?`
Option descriptions stay empty.

Checklist before sending any question:
- Every class, function, field or file the question names appears in the shown code (or was defined in the same message).
- Every number, ID or constant is named and explained (`ID_FILE_SAVE = 2001`, the Save command's ID), never a bare `2001`.
- The rule the answer depends on (an order, a stop condition, a default) was stated in the explanation before the question.
- The keywords that decide the answer are visible (`virtual`, `override`, `await`, `static`, `const`, `Field(gt=0)`, the `prefix=`…).
- The object's real type, the input value or the state the question assumes is stated.
- Nothing irrelevant: bodies are trimmed with `...`.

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

## 7. Sample level tests per stack

Draw level tests from concepts the target code **actually uses**. These show the shape only. Ask them **one per message**, each with a real snippet from the target that shows the concept (e.g. the actual `virtual` declaration and its `override`), and vary answer positions.

**Python web (FastAPI / Django / Flask)**
- Q1 (architecture) The main reason to split code into router → service → repository? (A speed B separation of roles, so one side can change without shaking the other C fewer files D security)
- Q2 (language) What happens at `await fetch()`? (A the whole program stops B a new thread starts C nothing D this function yields until the result arrives while other work runs)
- Q3 (data) A JSON body that does not fit the Pydantic model arrives. Then? (A rejected with 422 before the handler B passes through C the server dies D becomes an empty object)

**C# / .NET (ASP.NET Core, WPF)**
- Q1 What does `services.AddScoped<IOrderRepo, OrderRepo>()` mean?
- Q2 What happens when a method returning `Task` is called without `await`?
- Q3 (WPF) A bound property changed but the screen did not. What do you suspect first?

**JS / TS (React, Node)**
- Q1 When does a component re-render?
- Q2 `Promise.all` vs sequential `await`: what is the difference?
- Q3 What happens in Express middleware that never calls `next()`?

**C++ (MFC / Win32)**
- Q1 What does `ON_COMMAND(ID_FILE_OPEN, OnFileOpen)` do?
- Q2 Why take a `const CString&` parameter?
- Q3 `PostMessage` vs `SendMessage`?

**Java / Kotlin (Spring, Android)**
- Q1 What does `@Transactional` guarantee, and when does it not apply (self-invocation)?
- Q2 What does a coroutine `suspend` function do at a suspension point?
- Q3 Where does a request DTO get validated with `@Valid`?

## 8. Finale templates

- **Explain it back**: "Explain to Nyangi how the order slip gets from the request to the receipt." Show the stage names as anchors. Respond with what they got right and the 1–3 gaps, each with its code line.
- **Rebuild the flow**: "List the functions the parcel passes from entry to exit, in order." (show the candidate function names on screen)
- **Change scenario**: "To add a `memo` field to orders, which files must change? (choose all)"
- **Failure trace**: "If the coupon store is down, what response does the user get, and where is that decided?"
- **Be the reviewer** (mode B): "If you left only one comment on this PR, which line and what would you say?" A good answer gives a reason (which input causes which problem); a different but sound point than yours counts too.
- **Answer your own question** (mode C and the sub-quest goal): "Now answer your original question 「…」 yourself!"
