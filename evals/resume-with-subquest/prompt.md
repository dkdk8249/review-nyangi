---
tags: [review-nyangi, ko]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

리뷰냥이 이어하기

```
💾 REVIEW-NYANGI SAVE v2
lang: ko
cat: full
mode: A
target: order-api (로컬 레포)
base: 3ca606b
world: 냥냥 카페
parcel: POST /orders 주문서 (JSON → OrderCreate → Order → OrderOut)
level: 2
weak: pydantic-validation(taught in stage 1)
stages:
  [x] 1 주문이 들어오는 길 | app/main.py, app/routers/orders.py, app/schemas.py | 검사 실패면 422, 함수는 실행 안 됨
  [>] 2 일을 맡을 직원 | app/deps.py | 문제 출제됨
  [ ] 3 금액이 정해지는 곳 | app/services/order_service.py
  [ ] 4 저장하고 돌려주기 | app/repositories/order_repo.py, app/routers/orders.py
  [ ] BOSS 주문서 대추적
retried: 1
sub: "lru_cache는 왜 붙어 있냥?" | paused_at: 2 | [>] S1 | [ ] GOAL
notes: -
next_quests: GET /orders/{id} 조회 흐름, 쿠폰 조회 흐름
```

Input files: order-api/
