# Demo transcripts

First-turn outputs of Review-Nyangi on the sample material in [`examples/`](../examples). Each prompt is also an eval case in [`evals/`](../evals).

> These were produced by following the skill by hand during development and checked against the eval graders by the author, not by an independent run. Run `claude plugin eval` (see the README) for an independent check.

Questions come **one at a time**, and each one shows the code (or evidence) it is about. The A–D options are printed as text here; in Claude Code they appear as a selection list through `AskUserQuestion`, with a free-text box for `don't know`, `hint` or any question.

For full multi-turn walkthroughs (wrong answer → diagnosis → tutorial → return, sub-quests, save, boss, clear report) see [`example-session.ko.md`](../skills/review-nyangi/references/example-session.ko.md) and [`example-session.en.md`](../skills/review-nyangi/references/example-session.en.md). Knowledge quests are described in [`knowledge-quests.md`](../skills/review-nyangi/references/knowledge-quests.md).

## Contents
- 🇰🇷 Korean · knowledge quest from attached notes, first turn
- 🇯🇵 Japanese · repo quest, first turn
- 🇺🇸 English · question quest, first turn
- 🇰🇷 Korean · repo quest (C# WPF), first turn
- 🇰🇷 Korean · change quest (PR diff), first turn
- 🇰🇷 Korean · question quest, first turn
- 🇰🇷 Korean · resume from a save block with an open sub-quest

---

## 🇰🇷 Korean · knowledge quest from attached notes, first turn

**User**

> 리뷰냥이, 이 정수 처리 노트로 공부하고 싶어. 퀘스트로 해줘
> 
> Input files: water-treatment-notes.md

**Review-Nyangi**

````markdown
🐾 리뷰냥이 등장이다냥! 오늘 탐험할 곳은 「정수 처리 공정」이다냥.

🔭 정찰 보고: 첨부 노트 `water-treatment-notes.md` (7개 절 + 한 줄 요약) · 이 노트를 근거로 진행한다냥. 노트에 없는 내용을 덧붙일 땐 출처나 "일반 지식"이라고 꼭 표시하겠다냥.

🌍 세계관: 냥이네 대청소 — 정전기 때문에 흩날리던 먼지를 물을 뿌려 엉기게 하고, 살살 쓸어 뭉치로 키우고, 걸레로 닦고, 살균 스프레이까지 뿌리는 청소 순서에 빗대 보겠다냥.
📦 진짜 주인공은 강에서 막 들어온 **물방울 하나**다냥. 이 물방울이 수도꼭지까지 가는 길을 따라간다냥.

🗺️ 퀘스트 맵 「물방울 하나의 여행」
  ⬜ STAGE 1 착수정 — 원수 받기
  ⬜ STAGE 2 혼화 — 빠르게 섞기
  ⬜ STAGE 3 플록 형성 — 천천히 키우기
  ⬜ STAGE 4 침전 — 가라앉히기
  ⬜ STAGE 5 여과 — 걸러내기
  ⬜ STAGE 6 소독과 공급 — 지키며 내보내기
  👑 BOSS 흐린 물 미스터리
🧭 다음 퀘스트 후보: 침전지 슬러지는 어디로 가나 · 고도정수처리(오존·활성탄)

⏩ 퀴즈 없이 정리만 듣고 싶으면 `정답만`이라고 하라냥.
⌨️ 명령어: `힌트` · `맵` · `세이브` · `스킵`(튜토리얼) · `난이도 업/다운` · `언어 <언어>` · `냥체 풀/살짝/끄기` · 궁금한 건 언제든 그냥 물어보라냥 (🔀 서브 퀘스트가 열린다냥!)

🎯 출발 전 레벨 테스트다냥! (1/3) 몰라도 괜찮으니 `모름`이라고 솔직하게 답해달라냥.

Q1. 노트의 한 줄 요약이다냥. 이 공정 전체의 큰 목적에 가장 가까운 건 뭐냥?
> 원수 → (빠르게 섞어) 입자 전하 중화 → (천천히 섞어) 플록 키우기 → 가라앉히기 → 걸러내기 → 소독 → 저장·공급
> — `water-treatment-notes.md` 「한 줄 요약」

  A. 물의 온도를 일정하게 맞추기
  B. 물맛을 달게 바꾸기
  C. 물을 빠르게 많이 퍼 올리기
  D. 탁한 입자와 병원성 미생물을 없애 마실 수 있는 물로 만들기

👉 A~D 중 하나로 답해달라냥! 직접 입력으로 `모름`·`힌트`·궁금한 질문을 써도 된다냥!
````

---

## 🇯🇵 Japanese · repo quest, first turn

**User**

> レビューにゃんこ、order-api がどう動いているのか段階的に理解したいです。
> 
> Input files: order-api/

**Review-Nyangi**

````markdown
🐾 レビューにゃんこ登場だにゃ！今日探検するのは `order-api` だにゃ。

🔭 偵察レポート：Python · FastAPI · Pydantic v2 · メモリ保存 · エントリーポイント `app/main.py`

🌍 世界観：ラーメン屋の食券機 — お客さんの食券（📦）がカウンターに届いて、確認・会計・保管を経てレシートになって出ていくまでを追いかけるにゃ。

🗺️ クエストマップ「食券1枚の旅」
  ⬜ STAGE 1 カウンター — 注文の受付
  ⬜ STAGE 2 検品台 — 食券のチェック
  ⬜ STAGE 3 スタッフ配置 — 担当にゃんこの呼び出し
  ⬜ STAGE 4 レジ — 小計の計算
  ⬜ STAGE 5 クーポン窓口 — 割引の計算
  ⬜ STAGE 6 倉庫とレシート — 保存と応答
  👑 BOSS 食券大追跡
🧭 次のクエスト候補：注文照会の流れ（`GET /orders/{id}`）· クーポン照会の流れ

⌨️ コマンド：`ヒント` · `マップ` · `セーブ` · `スキップ`（チュートリアル）· `レベルアップ/ダウン` · `言語 <コード>` · `猫語 全開/控えめ/オフ` · 気になることはいつでも聞いてにゃ（🔀 サブクエストが始まるにゃ！）

🎯 出発前のレベルテストだにゃ！（1/3）わからなければ `わからない` と正直に答えてにゃ。

Q1. このレポは下のように router → service → repository へ仕事を渡してるにゃ。こう分ける一番の理由はどれにゃ？
```python
# app/routers/orders.py:15
order = await service.place_order(req)      # router は service に任せる
# app/services/order_service.py:28
return await self.orders.save(order)        # service は repository に任せる
```
  A. 実行速度が上がるから
  B. ファイル数を減らすため
  C. 役割を分けて、片方を変えてももう片方が揺れにくくするため
  D. セキュリティのため

👉 A〜Dから一つ選んでにゃ！自由入力欄に `わからない`・`ヒント`・質問を書いてもOKだにゃ。
````

---

## 🇺🇸 English · question quest, first turn

**User**

> ok review-nyangi, in order-api where and how is the coupon discount calculated? quiz me on it instead of just telling me
> 
> Input files: order-api/

**Review-Nyangi**

````markdown
🐾 Review-Nyangi has arrived-nya! You asked a question, so today it's a question quest, meow~
👑 Today's boss is your own question: 「Where and how is the coupon discount calculated?」 At the end, you'll answer it yourself-nya!

🔭 Recon: Python · FastAPI · 3 files on the path (`app/schemas.py`, `app/services/order_service.py`, `app/repositories/coupon_repo.py`)

🌍 World: The Pizza Place — a coupon code clipped to the order slip (📦) travels past the register until it turns into money off-meow~

🗺️ Quest map 「Where Did My Coupon Go?」
  ⬜ STAGE 1 Clipped to the slip
  ⬜ STAGE 2 The coupon binder
  ⬜ STAGE 3 Turning a code into money off
  🎯 BOSS Answer your own question

⏩ Want just the answer-nya? Say `answer only` and I'll tell you straight, nyo quest needed~
⌨️ Commands: `hint` · `map` · `save` · `skip` (tutorials) · `level up/down` · `lang <code>` · `cat full/light/off` · Ask me anything anytime-nya! (it opens a 🔀 sub-quest)

🎯 Quick level test, just 2 questions-nya! (1/2) Not sure? Just answer `?`, nyo problem~

Q1. Nyow, what does the `coupon_code` line below mean?
```python
# app/schemas.py:9-12
class OrderCreate(BaseModel):
    customer_id: str
    items: list[OrderItemIn] = Field(min_length=1)
    coupon_code: str | None = None          # ← this one
```
  A. A string is required
  B. Only numbers are allowed
  C. It can be left out, and then it's `None`
  D. Only an empty string is allowed

👉 Just pick one of A–D-nya! The free-text box takes `?`, `hint` or any question too.
````

---

## 🇰🇷 Korean · repo quest (C# WPF), first turn

**User**

> 리뷰냥이 시작하자. PipeFlowCalc 폴더에 있는 WPF 프로젝트, 계산 버튼 누르면 결과가 화면에 나오기까지 전체 흐름을 파악하고 싶어
> 
> Input files: PipeFlowCalc/

**Review-Nyangi**

````markdown
🐾 리뷰냥이 등장이다냥! 오늘 탐험할 곳은 `PipeFlowCalc`다냥.

🔭 정찰 보고: C# · .NET 8 · WPF · 직접 만든 MVVM(`ViewModelBase`, `RelayCommand`) · 진입점 `App.xaml.cs`의 `OnStartup`

🌍 세계관: 냥냥 방송국 — 시청자(화면)가 보낸 사연 문자(관경·유량 📦)가 방송국에 접수되고, 계산실을 거쳐 생방송 자막(유속)으로 화면에 뜨기까지를 따라간다냥.

🗺️ 퀘스트 맵 「계산 버튼 한 번의 여행」
  ⬜ STAGE 1 개국 준비 — 방송국과 화면 연결
  ⬜ STAGE 2 사연 접수 — 입력값이 들어오는 길
  ⬜ STAGE 3 방송 버튼 — 계산 명령 출동
  ⬜ STAGE 4 계산실 — 유속 계산
  ⬜ STAGE 5 생방송 자막 — 결과가 화면에 뜨기까지
  👑 BOSS 자막 대추적
🧭 다음 퀘스트 후보: 입력칸에 숫자가 아닌 값을 넣었을 때의 흐름 · 계산 버튼이 켜지고 꺼지는 흐름

⌨️ 명령어: `힌트` · `맵` · `세이브` · `스킵`(튜토리얼) · `난이도 업/다운` · 궁금한 건 언제든 그냥 물어보라냥 (서브 퀘스트가 열린다냥!)

🎯 출발 전 레벨 테스트다냥! (1/3) 몰라도 괜찮으니 `모름`이라고 솔직하게 답해달라냥.

Q1. 이 프로젝트의 화면(XAML)은 값을 직접 갖지 않고, 아래처럼 `MainViewModel`에 연결돼 있다냥. MVVM에서 ViewModel의 역할로 가장 알맞은 건 뭐냥?
```csharp
// App.xaml.cs:12-15
var window = new MainWindow
{
    DataContext = new MainViewModel(hydraulics)
};
```
```xml
<!-- MainWindow.xaml:7, 10-11 -->
<TextBox Text="{Binding DiameterMm, UpdateSourceTrigger=PropertyChanged}" />
<Button Content="계산" Margin="0,12,0,0" Command="{Binding CalculateCommand}" />
<TextBlock Text="{Binding VelocityText}" FontSize="16" Margin="0,12,0,0" />
```
  A. 버튼·텍스트박스 같은 화면 컨트롤을 직접 만들고 배치한다
  B. 계산 결과를 데이터베이스에 저장한다
  C. 화면에 보여줄 값과 동작(명령)을 들고 있고, 화면은 바인딩으로 그걸 본다
  D. 화면이 멈추지 않게 스레드를 관리한다

👉 A~D 중 하나로 답해달라냥! 직접 입력으로 `모름`·`힌트`·궁금한 질문을 써도 된다냥!
````

---

## 🇰🇷 Korean · change quest (PR diff), first turn

**User**

> 리뷰냥이, order-api 레포의 fix/coupon-expiry 브랜치(coupon-expiry.diff) 이 PR이 뭘 바꾼 건지 단계별로 파악하고 싶어
> 
> Input files: order-api/, coupon-expiry.diff

**Review-Nyangi**

````markdown
🐾 리뷰냥이 등장이다냥! 이번엔 변경분 퀘스트다냥. 탐험할 곳은 `order-api`의 `fix/coupon-expiry` 브랜치다냥.

🔭 정찰 보고: Python · FastAPI · 변경 파일 1개 `app/services/order_service.py` (+10 / −1) · 커밋 "fix: reject expired coupons, add min order and discount cap"

🌍 세계관: 냥냥 카페 쿠폰 창구 — 손님 주문서에 붙은 쿠폰(📦)이 창구에 도착해서 할인 금액으로 바뀌기까지, 새로 생긴 검문소들을 따라간다냥.

🗺️ 퀘스트 맵 「쿠폰 창구 리모델링」
  ⬜ STAGE 0 브리핑 — 왜 고쳤을까
  ⬜ STAGE 1 유통기한 검사대
  ⬜ STAGE 2 최소 주문 금액 문턱
  ⬜ STAGE 3 할인 상한선
  👑 BOSS 파급효과 추적 & 리뷰어 되기
🧭 다음 퀘스트 후보: 주문 생성 전체 흐름(레포 퀘스트) · 쿠폰 조회 API 흐름

⌨️ 명령어: `힌트` · `맵` · `세이브` · `스킵`(튜토리얼) · `난이도 업/다운` · 궁금한 건 언제든 그냥 물어보라냥 (서브 퀘스트가 열린다냥!)

🎯 출발 전 레벨 테스트다냥! (1/3) 몰라도 괜찮으니 `모름`이라고 솔직하게 답해달라냥.

Q1. 이번 PR은 서비스 계층 안에서 아래처럼 예외를 던진다냥. 이렇게 `raise`하면 어떻게 되냥?
```python
# app/services/order_service.py:42-43 (변경 후)
        if coupon.expires_at < datetime.now():
            raise HTTPException(status_code=400, detail="coupon expired")
```
  A. 서비스 함수만 끝나고 라우터는 정상 응답(201)을 보낸다
  B. 예외가 라우터를 거쳐 위로 올라가고, FastAPI가 400 응답으로 바꿔서 돌려준다
  C. 서버가 재시작된다
  D. 예외는 무시되고 다음 줄이 실행된다

👉 A~D 중 하나로 답해달라냥! 직접 입력으로 `모름`·`힌트`·궁금한 질문을 써도 된다냥!
````

---

## 🇰🇷 Korean · question quest, first turn

**User**

> order-api에서 쿠폰 할인 금액은 어디서 어떻게 계산돼? 리뷰냥이로 퀴즈 풀면서 알아보고 싶어
> 
> Input files: order-api/

**Review-Nyangi**

````markdown
🐾 리뷰냥이 등장이다냥! 질문 퀘스트를 열었다냥.
👑 오늘의 보스 = 네 질문 「쿠폰 할인 금액은 어디서 어떻게 계산되냥?」
마지막엔 네가 직접 이 질문에 답하게 될 거다냥!

🔭 정찰 보고: Python · FastAPI · 관련 파일 3개 (`app/schemas.py`, `app/services/order_service.py`, `app/repositories/coupon_repo.py`)

🌍 세계관: 냥냥 카페 쿠폰 창구 — 주문서에 붙어 온 쿠폰 코드(📦)가 계산대를 지나 할인 금액으로 변신하기까지를 따라간다냥.

🗺️ 퀘스트 맵 「쿠폰 한 장의 행방」
  ⬜ STAGE 1 쿠폰이 붙어 오는 길
  ⬜ STAGE 2 쿠폰 장부 확인
  ⬜ STAGE 3 할인 금액 만들기
  🎯 BOSS 네 질문에 직접 답하기

⏩ 퀴즈 없이 바로 답만 듣고 싶으면 `정답만`이라고 하라냥. 그럼 곧장 알려주겠다냥.
⌨️ 명령어: `힌트` · `맵` · `세이브` · `스킵`(튜토리얼) · `난이도 업/다운` · 또 궁금한 게 생기면 그냥 물어보라냥 (서브 퀘스트가 열린다냥!)

🎯 짧은 레벨 테스트다냥! (1/2) 모르면 `모름`이라고 하면 된다냥.

Q1. 아래 `coupon_code` 줄은 무슨 뜻이냥?
```python
# app/schemas.py:9-12
class OrderCreate(BaseModel):
    customer_id: str
    items: list[OrderItemIn] = Field(min_length=1)
    coupon_code: str | None = None          # ← 이 줄
```
  A. 반드시 문자열을 보내야 한다
  B. 숫자만 넣을 수 있다
  C. 안 보내도 되고, 안 보내면 `None`이 된다
  D. 빈 문자열만 허용된다

👉 A~D 중 하나로 답해달라냥! 직접 입력으로 `모름`·`힌트`·궁금한 질문을 써도 된다냥!
````

---

## 🇰🇷 Korean · resume from a save block with an open sub-quest

**User**

> 리뷰냥이 이어하기
> 
> ```
> 💾 REVIEW-NYANGI SAVE v1
> mode: A
> target: order-api (로컬 레포)
> base: 3ca606b
> world: 냥냥 카페
> parcel: POST /orders 주문서 (JSON → OrderCreate → Order → OrderOut)
> level: 집냥이
> weak: pydantic-validation(cleared)
> stages:
>   [x] 1 카운터 | app/main.py, app/routers/orders.py | prefix="/orders"가 라우터 경로 앞에 붙는다
>   [x] 2 검수대 | app/schemas.py | 검증 실패면 422, 핸들러는 실행 안 됨
>   [>] 3 직원 배치 | app/deps.py:10-24 | 퀴즈 출제됨
>   [ ] 4 계산대 | app/services/order_service.py
>   [ ] 5 쿠폰 창구 | app/services/order_service.py
>   [ ] 6 창고 & 영수증 | app/repositories/order_repo.py, app/routers/orders.py
>   [ ] BOSS 주문서 대추적
> retried: 2
> sub: "lru_cache는 왜 붙어 있냥?" | paused_at: 3 | [>] S1 장부는 몇 권? | [ ] GOAL
> notes: -
> next_quests: GET /orders/{id} 조회 흐름, 쿠폰 조회 흐름
> ```
> 
> Input files: order-api/

**Review-Nyangi**

````markdown
🐾 다시 왔냥! 반갑다냥. 세이브 블록 잘 받았다냥.

🔍 변경 확인: 세이브 시점 `3ca606b` 이후 퀘스트 길 위 파일(`app/` 아래)은 하나도 안 바뀌었다냥. 계획 그대로 간다냥.

📜 지난 줄거리
- STAGE 1 카운터: 주문서는 `prefix="/orders"` 안내판 덕에 `create_order`로 들어왔다냥.
- STAGE 2 검수대: 규칙에 어긋난 주문서는 422로 바로 반송되고, 핸들러는 실행조차 안 된다냥. 🎓 튜토리얼도 클리어했다냥!
- STAGE 3 직원 배치: 퀴즈를 풀다가 `lru_cache`가 궁금해져서 서브 퀘스트로 들어왔었다냥.

🗺️ 메인: ✅1 → ✅2 → ⏸3 → ⬜4 → ⬜5 → ⬜6 → 👑
     └ 🔀 서브 「`lru_cache`는 왜 붙어 있냥?」: 🐱S1 장부는 몇 권? → 🎯 네 질문에 직접 답하기
(바로 답만 듣고 싶으면 `정답만`이라고 하라냥)

🐾 SUB S1 「장부는 몇 권?」
📦 택배 위치: 주문서는 카운터 냥이 손에서 대기 중이다냥. 지금은 장부를 꺼내 오는 순간을 들여다본다냥.

🧶 냥이 비유
손님이 올 때마다 장부를 새 공책으로 바꾼다면, 어제 적은 주문이 오늘 공책에는 없을 거다냥. `@lru_cache`는 "처음 꺼낸 공책을 기억해 뒀다가 다음에도 그걸 줘"라는 메모다냥.

🔍 핵심 코드 — `app/deps.py:10-12`, `app/repositories/order_repo.py:9-10`
```python
@lru_cache                                   # ← ①
def get_order_repo() -> OrderRepository:
    return OrderRepository()
```
```python
def __init__(self) -> None:
    self._orders: dict[str, Order] = {}      # ← ② 주문이 적히는 곳 (메모리)
```

💡 비유 ↔ 코드 연결
- ① `lru_cache` = 함수의 첫 호출 결과를 기억해 두고, 같은 인자로 다시 부르면 저장해 둔 걸 돌려준다냥. 이 함수는 인자가 없으니 늘 같은 `OrderRepository` 객체가 나온다냥.
- ② 주문은 DB가 아니라 이 딕셔너리(메모리)에 적힌다냥. 공책이 바뀌면 적어 둔 내용도 없다냥.

❓ 퀴즈 [예측형]
`@lru_cache`를 지운 상태에서 주문을 하나 만들고, 그 `order_id`로 `GET /orders/{id}`를 부르면 어떻게 되냥?
  A. 정상 조회된다
  B. 404 "order not found"
  C. 422 검증 에러
  D. 서버가 죽는다

👉 답을 말해달라냥! (막히면 `힌트`)
````
