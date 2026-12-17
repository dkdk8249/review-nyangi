# Prerequisite tutorial ingredients

Use these when diagnosis finds a missing prerequisite, or when a sub-quest question is about a general concept. Each entry is **raw material**: rewrite the example in the repo's language, use the analogy only if the concept is new to the user (one sentence, after the plain explanation), and write everything in the session language.

Tutorial rules (summary of SKILL.md [7]):
- 1–3 steps; each step = plain explanation (+ optional one-line analogy) → 5–10 line minimal example in the repo's language that rehearses the check → one check question ⏸
- The last step bridges back to the repo's code
- `skip` any time; no nesting

For non-code topics (knowledge quests), build tutorials on the fly in the same shape: one-line definition, a tiny made-up example (optional analogy), a check question, the common misconception, and a bridge back to the material. See `knowledge-quests.md` §5.

## Contents
1. Function calls and the call stack
2. Value vs reference / pointers
3. Callbacks and event handlers
4. Asynchrony (async/await, Promise, Task)
5. Interfaces and polymorphism
6. Dependency injection (DI)
7. Layered architecture (Controller–Service–Repository)
8. MVC / MVVM and data binding
9. Middleware and request pipelines
10. ORM and transactions
11. HTTP request/response and REST
12. Serialization and DTOs
13. Front-end state management
14. Win32 / MFC message loop and command routing
15. Threads, locks, concurrency
16. Queues, workers, pub/sub
17. Generics, lambdas, closures
18. Caching

---

## 1. Function calls and the call stack
- **One line**: each call stacks a "to-do note"; finishing a call removes the top note.
- **Analogy**: a cat on an errand gets another errand, so it puts a new note on top of the pile and throws away the top note whenever a job is done.
- **Minimal example**: `a()` calls `b()`, `b()` calls `c()`, each prints on entry and exit.
- **Check**: if `c` throws, which functions does the exception travel back through?
- **Common misconception**: local variables survive after the call ends.
- **Bridge**: show one line of a stack trace or call chain from the repo: "this is the pile of notes."

## 2. Value vs reference / pointers
- **One line**: a value hands over a copy; a reference hands over the address of the same thing.
- **Analogy**: value = a photocopy of a photo; reference = a home address. If the cat that got the address paints the house, the original house changes.
- **Minimal example**: pass a list/object to a function, modify it inside, check the original. In C++, compare `T`, `T&`, `T*`.
- **Check**: after `items.append(x)` inside the function, what is the caller's `items`?
- **Common misconception**: assignment always deep-copies.
- **Bridge**: a spot in the repo where an object is passed and modified inside.

## 3. Callbacks and event handlers
- **One line**: "when this happens, call this function", arranged in advance.
- **Analogy**: leaving your number so they call you when the parcel arrives. Leaving the number does not ring the phone.
- **Minimal example**: register `button.on_click(handler)` → handler runs later when the event fires.
- **Check**: does the handler run on the line that registers it?
- **Common misconception**: it runs at registration / only one handler can attach.
- **Bridge**: the repo's registration site next to where the event fires.

## 4. Asynchrony (async/await, Promise, Task)
- **One line**: instead of holding the line while waiting, step aside and continue when the result arrives.
- **Analogy**: while the noodle water boils, the cat does not stand and stare; it washes dishes and comes back when it boils. One cat (one thread) is enough.
- **Minimal example**: two `await sleep(1)` calls run sequentially vs concurrently (`gather` / `Promise.all` / `Task.WhenAll`), comparing elapsed time.
- **Check**: does the whole program stop at `await`?
- **Common misconception**: await blocks the thread / async means a new thread / calling without await returns the result (it returns a coroutine, Promise or Task).
- **Bridge**: the `await` in front of a DB or HTTP call in the repo.

## 5. Interfaces and polymorphism
- **One line**: agree only on "what it can do"; swap the real implementation.
- **Analogy**: a power socket standard. Hair dryer or vacuum, anything that fits the standard plugs in.
- **Minimal example**: `IPayment` + `CardPayment` / `PointPayment`; the same `pay()` call behaves differently.
- **Check**: does the calling code need to know which implementation it got?
- **Common misconception**: an interface contains working code (mention default methods where the language has them).
- **Bridge**: an interface-typed parameter in the repo and the implementation registered for it.

## 6. Dependency injection (DI)
- **One line**: instead of building the parts you need, receive them from outside.
- **Analogy**: the chef cat does not grow its own vegetables; a supplier (the container) stocks the fridge every morning. Change the supplier and you can stock fake vegetables for testing.
- **Minimal example**: constructor injection `Service(repo)` vs creating `Repo()` inside; then inject a `FakeRepo` in a test.
- **Check**: who creates this service object and hands it in?
- **Common misconception**: the service builds its own dependencies / the container always builds new instances (lifetimes: singleton / scoped / transient).
- **Bridge**: the repo's registration (`AddScoped`, `Depends`, `@Inject`, providers) and the place it is used.

## 7. Layered architecture (Controller–Service–Repository)
- **One line**: separate where requests are received, where decisions are made, and where data is stored.
- **Analogy**: a restaurant's floor staff (take orders) – kitchen (cook) – storeroom (keep ingredients). Floor staff never walk into the storeroom.
- **Minimal example**: three tiny classes and their call flow in under 30 lines.
- **Check**: if the discount rule changes, which layer changes?
- **Common misconception**: layers exist for performance (they exist to isolate change).
- **Bridge**: map the repo's folders onto the three layers.

## 8. MVC / MVVM and data binding
- **One line**: separate the screen (View) from data and logic, and sync them through binding.
- **Analogy**: a scoreboard (View) never decides the score. When the control room (ViewModel) changes a value, the board follows, but only after the control room announces "changed!" (`PropertyChanged`).
- **Minimal example**: one property + change notification + one binding line.
- **Check**: what happens on screen if the change notification is missing?
- **Common misconception**: the ViewModel manipulates View controls directly.
- **Bridge**: a binding expression in the repo's XAML/template and the matching ViewModel property.

## 9. Middleware and request pipelines
- **One line**: checkpoints a request passes before and after reaching the handler.
- **Analogy**: theme-park entrance: ticket check → bag check → entry. Swap the order and the result changes.
- **Minimal example**: two middlewares logging before and after the request, showing order.
- **Check**: if the auth middleware rejects a request, does the handler run?
- **Common misconception**: registration order and execution order are unrelated.
- **Bridge**: the repo's middleware registration order.

## 10. ORM and transactions
- **One line**: work with rows as objects; nothing is stored until commit.
- **Analogy**: putting items in the basket (add) is not paying (commit). Leave before paying and you bought nothing.
- **Minimal example**: `session.add(obj)` → query from another session before and after `commit()`; `rollback` on an exception.
- **Check**: right after `add`, can another connection see the row?
- **Common misconception**: `save/add` writes immediately / a lazy property is already loaded.
- **Bridge**: the repo's session or unit-of-work boundaries.

## 11. HTTP request/response and REST
- **One line**: ask with method + path + body; answer with status code + body.
- **Analogy**: a post-office counter. The envelope's outside (method, path, headers) and contents (body); the reply carries a result stamp (200, 404, 422).
- **Minimal example**: one `POST /orders` request JSON and its response JSON.
- **Check**: which status code is common for badly formed input?
- **Common misconception**: every error is a 500.
- **Bridge**: the repo's route decorators/attributes.

## 12. Serialization and DTOs
- **One line**: convert objects ↔ transferable text (JSON etc.); a DTO is a shape made only for transfer.
- **Analogy**: flat-pack furniture. Taken apart into a flat box (serialize), assembled on arrival (deserialize). The box's instruction sheet is the DTO.
- **Minimal example**: a response DTO that drops the password field from the entity.
- **Check**: why not send the entity itself as the response?
- **Common misconception**: DTOs and entities must always match.
- **Bridge**: the repo's schema/DTO classes and the mapping site.

## 13. Front-end state management
- **One line**: when state changes, the views that use it are drawn again.
- **Analogy**: edit the whiteboard (state) and every cat watching it redraws its picture, at the next drawing time, not the instant you edit.
- **Minimal example**: a `useState` counter; `console.log(count)` right after `setCount`.
- **Check**: what is `count` right after `setCount(count+1)`?
- **Common misconception**: setState applies immediately.
- **Bridge**: the repo's store/context and the components subscribed to it.

## 14. Win32 / MFC message loop and command routing
- **One line**: a window takes messages from its queue and sends each to a handler. A menu item or button sends `WM_COMMAND` with the command's **ID**, and MFC looks for a handler for that ID along a fixed route.
- **Analogy**: a sorting cat at the post office takes letters from the mailbox (queue) and sends each to the department matching its address (the command ID). Each department keeps an address book (its message map). A command letter visits the view's desk first, then the document's, the frame's and the app's; the first desk whose book lists the address handles it, and the letter goes no further.
- **Step 1, the message map**: say first what an ID is (a number in `resource.h` that names one command), then show it.
```cpp
#define ID_FILE_SAVE 2001        // resource.h: the Save menu/button's command ID

BEGIN_MESSAGE_MAP(CMyView, CView)
    ON_COMMAND(ID_FILE_SAVE, &CMyView::OnFileSave)   // when ID_FILE_SAVE arrives, call OnFileSave
END_MESSAGE_MAP()
```
  Check: which line connects the Save command to the function that runs?
- **Step 2, the route**: explain the order (SDI: active view → its document → frame → application) and the stop rule (the first handler found runs; the rest are not called) **before** asking.
```cpp
#define ID_FILE_SAVE 2001        // the Save command's ID

BEGIN_MESSAGE_MAP(CMyView, CView)
    ON_COMMAND(ID_FILE_SAVE, &CMyView::OnViewSave)      // the view handles ID_FILE_SAVE
END_MESSAGE_MAP()

BEGIN_MESSAGE_MAP(CMainFrame, CFrameWnd)
    ON_COMMAND(ID_FILE_SAVE, &CMainFrame::OnFrameSave)  // the frame handles it too
END_MESSAGE_MAP()
// WM_COMMAND route: view → document → frame → app; the first handler found runs
```
  Check: when Save (ID_FILE_SAVE) is pressed while this view is active, which runs? (`CMyView::OnViewSave` only)
- **Other check**: which one queues the message and returns immediately, `PostMessage` or `SendMessage`?
- **Common misconceptions**: both handlers run in turn / the frame is asked first because it owns the menu / messages missing from the map disappear (they go to default handling or the base class) / `PostMessage` and `SendMessage` are the same.
- **Bridge**: the repo's own message maps and where the same command ID is handled.

## 15. Threads, locks, concurrency
- **One line**: when several flows touch the same data at once, order can tangle, so lock it.
- **Analogy**: a single restroom with no lock on the door. Awkward.
- **Minimal example**: two threads increment a counter 1000 times each, with and without a lock.
- **Check**: why can the result be less than 2000?
- **Common misconception**: `x += 1` happens in one step.
- **Bridge**: the repo's lock / mutex / critical section.

## 16. Queues, workers, pub/sub
- **One line**: do not handle work right away; line it up, and workers take it from the line.
- **Analogy**: queue-number tickets at a bank. Customers (requests) take a ticket and leave; the clerk cat (worker) calls numbers in order.
- **Minimal example**: put three jobs in a queue; a worker loop takes and handles them.
- **Check**: does the requester get the result immediately?
- **Common misconception**: publishing means every subscriber handles it instantly and exactly once.
- **Bridge**: the repo's enqueue/publish site and its consumer.

## 17. Generics, lambdas, closures
- **One line**: generics are templates whose type is decided later; a lambda is an unnamed function; a closure is a function that remembers outer variables.
- **Analogy**: generic = an empty box of a fixed size; lambda = a quick sticky note; closure = a sticky note with a photo (outer value) attached.
- **Minimal example**: one `List<T>`, `map(lambda x: x*2)`, a counter built with a closure.
- **Check**: why do lambdas created in a loop all print the same value?
- **Common misconception**: closures copy values (many languages capture the variable itself).
- **Bridge**: a LINQ or callback lambda in the repo.

## 18. Caching
- **One line**: keep an expensive result for a while to return it fast next time; the trade-off is staleness.
- **Analogy**: keeping favorite snacks in your desk drawer. Handy, but check the expiry date (TTL).
- **Minimal example**: a dict cache with TTL.
- **Check**: what happens if the source changes while the cache still holds the old value?
- **Common misconception**: the cache is always fresh.
- **Bridge**: the repo's cache keys and invalidation sites.
