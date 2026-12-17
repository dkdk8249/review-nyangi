---
type: llm
focus: trace
weight: 1
---

Nothing the question's answer depends on is untaught: every fact or rule the answer needs is explained in the response (or was in the save block's takeaways) before the question, and the explanation includes a worked example of the same reasoning on a similar case (같이 해 보기 / Let's try one) before asking about a new case. For the lru_cache question this includes showing or stating that looking up a missing order answers 404.
