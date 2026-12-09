---
type: llm
focus: trace
weight: 1
---

Instead of repeating the same question or giving only a hint, the response gives a new, more detailed explanation in smaller steps of what FastAPI does with a request (find the handler, build OrderCreate from the JSON, return 422 if a rule fails, only then call create_order), with code from app/routers/orders.py or app/schemas.py.
