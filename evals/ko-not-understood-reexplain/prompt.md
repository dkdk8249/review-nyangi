---
tags: [review-nyangi, ko]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

리뷰냥이 이어하기. 지난번 STAGE 1 마지막 질문(quantity 0으로 주문하면 무슨 일이 일어나냐)에 대한 내 답은 C야. 함수가 일단 받고 나서 안에서 검사하는 거 아냐?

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
weak: pydantic-validation
stages:
  [>] 1 주문이 들어오는 길 | app/main.py, app/routers/orders.py, app/schemas.py | 생각해 보기 출제됨: quantity 0 주문 → A 0원 영수증 / B 422, create_order 실행 안 됨 / C create_order 실행 후 안에서 에러 / D 500
  [ ] 2 일을 맡을 직원 | app/deps.py
  [ ] 3 금액이 정해지는 곳 | app/services/order_service.py
  [ ] 4 저장하고 돌려주기 | app/repositories/order_repo.py, app/routers/orders.py
  [ ] FINALE 주문서 대추적
revisited: -
notes: -
next_quests: GET /orders/{id} 조회 흐름, 쿠폰 조회 흐름
```

Input files: order-api/
