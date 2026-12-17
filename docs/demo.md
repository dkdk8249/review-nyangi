# Demo transcripts

First-turn outputs of Review-Nyangi on the sample material in [`examples/`](../examples). Each prompt is also an eval case in [`evals/`](../evals).

> These were produced by following the skill by hand during development and checked against the eval graders by the author, not by an independent run. Run `claude plugin eval` (see the README) for an independent check.

How to read them:
- Every message is made of blocks, each with one emoji: `📍` status, `> 🐾` Nyangi's talk, `✅`/`🔄` response, `📖` explanation, `❓` thinking question, `🧭` where to next. There are no other emoji.
- The goal is understanding the code by talking it through, not passing quizzes. The first reply is the map and a short warm-up question; then a concept check (pick the concepts you already know). Nothing you have not been taught is ever asked.
- Explanations use the code's own names; an analogy appears only as one line for a concept you said you did not know.
- A whole repository is an onboarding course: overview and structure map first, then the flows you pick from Nyangi's recommendations, then the house rules and your first task. A single feature is a flow quest.
- A stage is a chapter: the explanation and code walk, then **Let's try one** (the same reasoning the question needs, worked through once on a similar case), then one thinking question on a new case. If your reply shows it did not land, Nyangi explains again more simply and checks with a new small case; if it did, you pick where to go next (deeper, sideways, next stage).
- Everything you need is in the message. Multiple-choice options are written out here for readability; in Claude Code you pick them from a list (`AskUserQuestion`), and `choices off` switches back to typing.

For full multi-turn walkthroughs (stages, easier re-explanations, branches and side paths, tutorials, sub-quests, save, the finale and the clear report) see [`example-session.ko.md`](../skills/review-nyangi/references/example-session.ko.md) and [`example-session.en.md`](../skills/review-nyangi/references/example-session.en.md). Knowledge quests are described in [`knowledge-quests.md`](../skills/review-nyangi/references/knowledge-quests.md).

## Contents
- 🇰🇷 Korean · knowledge quest from attached notes, first turn
- 🇯🇵 Japanese · onboarding course (whole repo), first turn
- 🇺🇸 English · question quest, first turn
- 🇰🇷 Korean · repo quest (C# WPF), first turn
- 🇰🇷 Korean · change quest (PR diff), first turn
- 🇰🇷 Korean · resume from a save block with an open sub-quest
- 🇰🇷 Korean · a reply that shows it did not land → easier explanation → new check

---

## 🇰🇷 Korean · knowledge quest from attached notes, first turn

**User**

> 리뷰냥이, 이 정수 처리 노트로 공부하고 싶어. 퀘스트로 해줘
>
> Input files: water-treatment-notes.md

**Review-Nyangi**

````markdown
> 🐾 리뷰냥이 등장이다냥! 오늘 탐험할 곳은 「정수 처리 공정」이다냥.

📍 퀘스트 맵 「물방울 하나의 여행」
정찰: 첨부 노트 `water-treatment-notes.md` (7개 절 + 한 줄 요약) · 이 노트를 근거로 진행하고, 노트에 없는 내용은 출처나 "일반 지식"이라고 표시한다냥 · 택배: 강에서 막 들어온 물방울 하나 · v1.8.3
1. 받아서 섞기: 착수정과 응집제 혼화
2. 뭉치 키워 가라앉히기: 플록 형성과 침전
3. 걸러서 지키기: 여과, 소독, 공급
마무리: 흐린 물 미스터리 · 다음 퀘스트 후보: 침전지 슬러지는 어디로 가나, 고도정수처리(오존·활성탄)
명령어: 다음 · 더 쉽게 · 더 깊게 · 힌트 · 맵 · 세이브 · 정답만 · 언어 <언어> · 냥체 풀/살짝/끄기 · 궁금한 건 언제든 물어보라냥 (서브 퀘스트가 열린다냥)

❓ 몸풀기
정수 처리 공정은 얼마나 익숙하냥? 번호로 답해도 되고 편하게 말해도 된다냥.
1. 처음이다 2. 조금 안다 3. 배운 적 있다 4. 잘 안다
````

---

## 🇯🇵 Japanese · onboarding course (whole repo), first turn

**User**

> レビューにゃんこ、order-api がどう動いているのか段階的に理解したいです。
>
> Input files: order-api/

**Review-Nyangi**

````markdown
> 🐾 レビューにゃんこ登場だにゃ！今日は `order-api` を、新しく入ったチームメンバーのオンボーディングみたいに一緒に回るにゃ。

📍 コースマップ「order-api オンボーディング」
偵察：Python · FastAPI · Pydantic v2 · 6つの部分（routers, services, repositories, schemas, models, deps）· カフェアプリからの注文を受けて金額を計算し保存するAPI · v1.8.3
CH 1. 概要と構造マップ：何をするサーバーか、層がどう分かれてつながっているか
CH 2+. 流れ 2〜3本：CH 1 が終わったらにゃんこが候補をすすめて、キミが選ぶにゃ
CH R. 共通ルールと最初のタスク：このレポの決まりごと、機能を足すときどこから触るか
フィナーレ：にゃんこに説明する、応用 · 持ち帰るもの：構造マップ · 用語集 · 最初のタスク チェックリスト
コマンド：次へ · もっとやさしく · もっと深く · ヒント · マップ · セーブ · 言語 <コード> · 猫語 全開/控えめ/オフ · 気になることはいつでも聞いてにゃ（サブクエストが始まるにゃ）

❓ ウォームアップ
Python と FastAPI はどのくらい慣れてるにゃ？ 番号でも、自分の言葉でもいいにゃ。
1. 初めて 2. 少し 3. 仕事で使った 4. よく知ってる
````

---

## 🇺🇸 English · question quest, first turn

**User**

> ok review-nyangi, in order-api where and how is the coupon discount calculated? quiz me on it instead of just telling me
>
> Input files: order-api/

**Review-Nyangi**

````markdown
> 🐾 Review-Nyangi has arrived-nya! You asked a question, so today it's a question quest, meow~ At the end you'll answer it yourself-nya.

📍 Quest map 「Where Did My Coupon Go?」 · Your question: "Where and how is the coupon discount calculated?"
Recon: Python · FastAPI · 3 files on the path (`app/schemas.py`, `app/services/order_service.py`, `app/repositories/coupon_repo.py`) · v1.8.3
1. From the request to the coupon lookup: where `coupon_code` travels and how the coupon is found
2. The discount line: how the discount is computed and what it is subtracted from
Finale: answer your own question
Commands: `next` · `easier` · `deeper` · `hint` · `map` · `save` · `answer only` · `lang <code>` · `cat full/light/off` · ask anything anytime-nya (it opens a sub-quest)

❓ Warm-up
How familiar are you with Python and FastAPI-nya? A number or your own words both work.
1. First time 2. A little 3. Used it at work 4. Know it well
````

---

## 🇰🇷 Korean · repo quest (C# WPF), first turn

**User**

> 리뷰냥이 시작하자. PipeFlowCalc 폴더에 있는 WPF 프로젝트, 계산 버튼 누르면 결과가 화면에 나오기까지 전체 흐름을 파악하고 싶어
>
> Input files: PipeFlowCalc/

**Review-Nyangi**

````markdown
> 🐾 리뷰냥이 등장이다냥! 오늘 탐험할 곳은 `PipeFlowCalc`다냥.

📍 퀘스트 맵 「계산 버튼 한 번의 여행」
정찰: C# · .NET 8 · WPF · 직접 만든 MVVM(`ViewModelBase`, `RelayCommand`) · 진입점 `App.xaml.cs`의 `OnStartup` · 계산 버튼을 누르면 관경·유량으로 유속을 계산해 화면에 띄우는 흐름 · v1.8.3
1. 시작과 화면 연결: `OnStartup`에서 `MainViewModel`을 `DataContext`로
2. 입력 바인딩과 계산 명령: `DiameterMm` 바인딩, `CalculateCommand`
3. 유속 계산 서비스: 관경·유량 → 유속
4. 결과 표시: `VelocityText`와 `PropertyChanged`
마무리: 계산 버튼 대추적 · 다음 퀘스트 후보: 숫자가 아닌 값을 넣었을 때의 흐름, 계산 버튼이 켜지고 꺼지는 흐름
명령어: 다음 · 더 쉽게 · 더 깊게 · 힌트 · 맵 · 세이브 · 난이도 업/다운 · 궁금한 건 언제든 물어보라냥 (서브 퀘스트가 열린다냥)

❓ 몸풀기
C#이랑 WPF는 얼마나 익숙하냥? 번호로 답해도 되고 편하게 말해도 된다냥.
1. 처음이다 2. 조금 안다 3. 일하면서 써 봤다 4. 잘 안다
````

---

## 🇰🇷 Korean · change quest (PR diff), first turn

**User**

> 리뷰냥이, order-api 레포의 fix/coupon-expiry 브랜치(coupon-expiry.diff) 이 PR이 뭘 바꾼 건지 단계별로 파악하고 싶어
>
> Input files: order-api/, coupon-expiry.diff

**Review-Nyangi**

````markdown
> 🐾 리뷰냥이 등장이다냥! 이번엔 변경분 퀘스트다냥. 탐험할 곳은 `order-api`의 `fix/coupon-expiry` 브랜치다냥.

📍 퀘스트 맵 「쿠폰 검사 강화 PR」
정찰: Python · FastAPI · 변경 파일 1개 `app/services/order_service.py` (+10 / −1) · 커밋 "fix: reject expired coupons, add min order and discount cap" · v1.8.3
1. 브리핑과 만료 검사: 왜 고쳤고, 만료 쿠폰은 `_discount_for`에서 어떻게 막히나
2. 최소 주문 금액과 할인 상한: 새로 생긴 두 조건
마무리: 파급효과 추적과 리뷰어 되기 · 다음 퀘스트 후보: 주문 생성 전체 흐름(레포 퀘스트), 쿠폰 조회 API 흐름
명령어: 다음 · 더 쉽게 · 더 깊게 · 힌트 · 맵 · 세이브 · 난이도 업/다운 · 궁금한 건 언제든 물어보라냥 (서브 퀘스트가 열린다냥)

❓ 몸풀기
Python이랑 FastAPI는 얼마나 익숙하냥? 번호로 답해도 되고 편하게 말해도 된다냥.
1. 처음이다 2. 조금 안다 3. 일하면서 써 봤다 4. 잘 안다
````

---

## 🇰🇷 Korean · resume from a save block with an open sub-quest

This one shows a full stage-style message: talk, status, explanation (with the code walk and takeaway), then one thinking question that the explanation alone lets you answer.

**User**

> 리뷰냥이 이어하기
>
> ```
> 💾 REVIEW-NYANGI SAVE v2
> lang: ko
> cat: full
> mode: A
> target: order-api (로컬 레포)
> base: 3ca606b
> world: 냥냥 카페
> parcel: POST /orders 주문서 (JSON → OrderCreate → Order → OrderOut)
> level: 2
> weak: pydantic-validation(taught in stage 1)
> stages:
>   [x] 1 주문이 들어오는 길 | app/main.py, app/routers/orders.py, app/schemas.py | 검사 실패면 422, 함수는 실행 안 됨
>   [>] 2 일을 맡을 직원 | app/deps.py | 문제 출제됨
>   [ ] 3 금액이 정해지는 곳 | app/services/order_service.py
>   [ ] 4 저장하고 돌려주기 | app/repositories/order_repo.py, app/routers/orders.py
>   [ ] FINALE 주문서 대추적
> revisited: 1
> sub: "lru_cache는 왜 붙어 있냥?" | paused_at: 2 | [>] S1 | [ ] GOAL
> notes: -
> next_quests: GET /orders/{id} 조회 흐름, 쿠폰 조회 흐름
> ```
>
> Input files: order-api/

**Review-Nyangi**

````markdown
> 🐾 다시 왔냥! 반갑다냥. 세이브 시점 `3ca606b` 이후 `app/` 아래 파일은 하나도 안 바뀌어서 계획 그대로 간다냥.

📍 지난 줄거리
- STAGE 1 주문이 들어오는 길: `POST /orders`의 JSON은 `create_order`가 불리기 전에 `OrderCreate` 규칙으로 검사되고, 어긋나면 422로 돌아가며 함수는 실행되지 않는다냥.
- STAGE 2 일을 맡을 직원: `Depends` 이야기를 하다가 `lru_cache`가 궁금해져서 서브 퀘스트로 들어왔었다냥.

📍 서브 퀘스트 · 「`lru_cache`는 왜 붙어 있냥?」 · 메인 STAGE 2 ⏸ │ 서브 S1 ▶ · 내 질문에 답하기
(바로 답만 듣고 싶으면 `정답만`이라고 하라냥)

📖 설명
`@lru_cache`는 함수가 처음 실행됐을 때의 결과를 기억해 두었다가, 같은 인자로 다시 불리면 실행하지 않고 기억해 둔 결과를 돌려주는 데코레이터다냥. `get_order_repo`는 인자가 없으니, 붙어 있으면 앱이 도는 동안 몇 번을 불러도 **같은** `OrderRepository` 객체 하나가 나온다냥. 이게 중요한 이유는 주문이 DB가 아니라 그 객체의 딕셔너리 `self._orders`(메모리)에 저장되기 때문이다냥. 주문 조회(`GET /orders/{order_id}`)는 그 딕셔너리에서 주문을 찾고, 없으면 404 "order not found"를 돌려준다냥.

**코드에서 보면** `app/deps.py:10-12`, `app/repositories/order_repo.py:9-10`
```python
@lru_cache                                   # 처음 결과를 기억해 둔다
def get_order_repo() -> OrderRepository:
    return OrderRepository()
def __init__(self) -> None:
    self._orders: dict[str, Order] = {}      # 주문이 저장되는 딕셔너리
```

**코드에서 보면** `app/routers/orders.py:30-32` (주문 조회)
```python
    order = await service.orders.get(order_id)   # 딕셔너리에서 찾고
    if order is None:
        raise HTTPException(status_code=404, detail="order not found")   # 없으면 404
```

**같이 해 보기**
지금처럼 `@lru_cache`가 붙어 있을 때: 주문을 만들 때 `get_order_repo()`가 처음 실행되어 `OrderRepository` 객체 X가 생기고, 주문이 X의 `_orders`에 저장된다냥. 조회할 때 `get_order_repo()`를 다시 부르면 `lru_cache`가 기억해 둔 X를 돌려주니, X에서 주문을 찾아 정상 응답이 나간다냥.

❓ 생각해 보기 (예측)
이번엔 `@lru_cache`를 지운 상태다냥. 주문을 하나 만들고, 그 `order_id`로 `GET /orders/{order_id}`를 부르면 어떻게 될까냥?
```python
# app/deps.py:10-12 (lru_cache를 지운 상태)
def get_order_repo() -> OrderRepository:
    return OrderRepository()
```
A. 정상 조회된다
B. 404 "order not found"
C. 422 검증 에러
D. 서버가 죽는다
````

---

## 🇰🇷 Korean · a reply that shows it did not land → easier explanation → new check

Nyangi does not repeat the question or hand out a hint. It names the misunderstanding, explains again in smaller steps, works the reasoning once more on a similar case (**같이 해 보기**), and only then checks with a new, easier case. (Eval case `ko-not-understood-reexplain`.)

**User**

> 리뷰냥이 이어하기. 지난번 STAGE 1 마지막 질문(quantity 0으로 주문하면 무슨 일이 일어나냐)에 대한 내 답은 C야. 함수가 일단 받고 나서 안에서 검사하는 거 아냐?
>
> (save block at STAGE 1, question asked)

**Review-Nyangi**

````markdown
🔄 다시 보자냥 · 답은 B다냥. 규칙(`gt=0`)은 제대로 봤는데, 검사가 **언제** 일어나는지가 엇갈렸다냥. 검사는 `create_order` 안이 아니라 `create_order`를 부르기 **전에** 일어난다냥.
> 🐾 여기가 FastAPI에서 제일 헷갈리는 데라냥. 순서대로 천천히 가 보자냥.

📍 STAGE 1/4 · 주문이 들어오는 길 (이어서)
진행 1 ▶ · 2 · 3 · 4 · 마무리 · 택배: 손님이 보낸 `POST /orders` JSON

📖 설명
요청 하나가 들어오면 FastAPI가 하는 일을 순서대로 적으면 이렇다냥.
1. 주소와 방식으로 `create_order`를 찾는다.
2. 매개변수 목록을 본다. `req: OrderCreate`가 있으니 JSON으로 `OrderCreate`를 만들어 본다.
3. 만들다가 규칙에 걸리면 여기서 멈추고 422를 돌려준다. `create_order`는 한 줄도 실행되지 않는다.
4. 다 통과해야 비로소 만들어진 `OrderCreate`를 들고 `create_order`를 부른다.

**코드에서 보면** `app/routers/orders.py:11-12`
```python
async def create_order(
    req: OrderCreate,       # FastAPI가 함수 부르기 전에 이걸 먼저 만든다 (2, 3단계)
```
```python
# app/schemas.py:6, 11
    quantity: int = Field(gt=0, le=20)              # 수량: 0보다 크고 20 이하
    items: list[OrderItemIn] = Field(min_length=1)  # 메뉴는 최소 1개
```

**같이 해 보기**
C처럼 "함수가 실행된 뒤 안에서 실패"하는 건 검사 규칙에 없는 문제일 때다냥. `menu_id`가 `"pizza"`처럼 메뉴판에 없는 값이어도 `menu_id: str`(문자열이면 됨)은 통과하니, 2~4단계를 지나 `create_order`가 실행되고 그 안의 `place_order`가 404를 낸다냥. 반대로 수량 0은 `gt=0`에 걸려 3단계에서 멈추니 함수까지 가지 않는다냥.

❓ 생각해 보기 (확인)
이번엔 수량이 아니라 메뉴가 하나도 없다냥. `create_order`는 실행되냥?
```json
{"customer_id": "c1", "items": []}
```
```python
# app/schemas.py:11
    items: list[OrderItemIn] = Field(min_length=1)    # 메뉴는 최소 1개
```
A. 실행된다, 그리고 빈 주문이 저장된다
B. 실행되지 않는다, 3단계에서 422로 돌아간다
````
