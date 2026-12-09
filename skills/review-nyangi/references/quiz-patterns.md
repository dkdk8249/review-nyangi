# Quiz patterns and wrong-answer diagnosis

Use this when writing quizzes. A good quiz has one property: **answering it right means the stage's key point landed, and answering it wrong reveals which misconception is in the way.**

Write quizzes in the session language (see the locale file). Examples below are in English; translate them, never the code inside them.

Knowledge quests (mode D) use everything here plus the extra quiz types, level-test pattern and boss templates in `knowledge-quests.md` §5.

## Contents
1. Private notes before asking
2. Quiz types
2b. Self-contained questions: bad vs good
3. Designing wrong options
4. Judging short answers
5. Wrong answer → diagnosis example
6. Sample level tests per stack
7. Boss question templates

---

## 1. Private notes before asking

Decide this before printing the quiz (never shown to the user):

```
key point: the one thing this stage must leave behind
answer: C
option A → misconception: "validation happens in the service layer" (🧩 lost the thread)
option B → misconception: "await blocks the thread" (📚 missing async prerequisite)
option D → misconception: "the return value goes straight out as the response" (🔎 missed detail)
hint 1: direction — "watch what happens just before the parcel leaves the counter"
hint 2: location — "look at order_service.py line 42"
variant quiz (after 3 misses): same concept, two-option easier version
```

## 2. Quiz types

| Type | When | Template |
|---|---|---|
| Multiple choice | Default for Levels 1–2. Best for diagnosis | "What does the parcel look like when it leaves STAGE 3?" A–D |
| Short answer | Recall one name or value | "Which function actually subtracts the discount?" |
| Prediction | Run the flow in your head (Level 3 favorite) | "What response comes back for `quantity=0`?" |
| Ordering | Stages with several steps | "Put these in execution order: ㉠ save ㉡ validate ㉢ discount" |
| Fill-in | The role of one line | "`____ repo.save(order)`: which keyword goes in the blank?" |
| What if deleted? | Meaning of a guard or side effect | "If line 42 were deleted, what bug appears?" |
| Why this design? | Design intent (Level 3) | "Why does `OrderService` receive `repo` instead of calling the DB directly?" |

**Always**
- Put the code the question is about inside the question (3–12 lines, `path:lines`), even if it was shown above.
- One question per message.

**Avoid**
- Memorizing line numbers or variable names ("What is the variable on line 42 called?")
- Questions answerable by common sense without reading the code
- Options where two can be read as correct
- Double negatives ("Which is not untrue?")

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

Choice-UI `question` (in case the text above is hidden while the list is open):
`CPipeWnd : public CBaseWnd · RenderDirect is virtual in CBaseWnd, overridden in CPipeWnd · CBaseWnd::OnPaint() calls RenderDirect() on a CPipeWnd object. Which RenderDirect runs?`
Option descriptions stay empty.

Checklist before sending any question:
- Every class, function, field or file the question names appears in the shown code (or was defined in the same message).
- The keywords that decide the answer are visible (`virtual`, `override`, `await`, `static`, `const`, `Field(gt=0)`, the `prefix=`…).
- The object's real type, the input value or the state the question assumes is stated.
- Nothing irrelevant: bodies are trimmed with `...`.

## 3. Designing wrong options

Each wrong option should stand for **one concrete misconception**, so the chosen option tells you the cause.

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
| MFC messages | messages missing from the map vanish (they fall through to default handling) / `SendMessage` and `PostMessage` are the same |
| WPF MVVM | the ViewModel touches View controls directly / the screen updates without `INotifyPropertyChanged` |
| React state | the value changes right after `setState` / children never re-render when the parent's state changes |
| Exceptions | any exception kills the program / `finally` runs only when nothing was thrown |

## 4. Judging short answers

- Accept synonyms and other phrasings ("validation" = "input check" = the locale's word for it).
- Ignore case and underscore differences in function names. If the user names a similar but different function, ask what that function does before judging.
- If the user describes the concept without the exact name, that is correct when the key point is there; give the exact name in the explanation.
- Half the answer → partly correct → ask about the missing piece.
- Answers in a different language from the session (e.g. English terms in a Korean session) are fine.

## 5. Wrong answer → diagnosis example

**Stage**: a FastAPI route receives `OrderService` and processes the order
**Quiz**: "In `service: OrderService = Depends(get_order_service)`, who creates the `OrderService` object?"
- A. The route function calls `OrderService()` itself
- B. FastAPI calls `get_order_service` and passes in what it returns ← answer
- C. Python creates it automatically from the type hint
- D. It is created once at startup and stored in a global

| User's answer | Diagnosis | Remedy |
|---|---|---|
| A | 📚 Missing DI concept (thinks dependencies are created directly) | Offer the DI tutorial |
| C | 📚 Misreads Python type hints (thinks hints create runtime behavior) | One diagnostic question → a short type-hint explanation if needed |
| D | 🔎 Missed detail (did not see that `get_order_service` runs per request) | Hint 1 → retry |

## 6. Sample level tests per stack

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

## 7. Boss question templates

- **Rebuild the flow**: "List the functions the 📦 parcel passes from entry to exit, in order (file names are a bonus)."
- **Change scenario**: "To add a `memo` field to orders, which files must change? (choose all)"
- **Failure trace**: "If the coupon store is down, what response does the user get, and where is that decided?"
- **Be the reviewer** (mode B): "If you left only one comment on this PR, which line and what would you say?" Passing needs a reason (which input causes which problem). A different but sound point than yours also passes.
- **Answer your own question** (mode C and sub-quest 🎯): "Now answer your original question 「…」 yourself!"
