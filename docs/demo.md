# Demo transcripts

First-turn outputs of Review-Nyangi on the sample material in [`examples/`](../examples). Each prompt is also an eval case in [`evals/`](../evals).

> These were produced by following the skill by hand during development and checked against the eval graders by the author, not by an independent run. Run `claude plugin eval` (see the README) for an independent check.

How to read them:
- Every message is made of blocks, each with one emoji: `📍` status, `> 🐾` Nyangi's talk, `✅`/`❌` result, `📖` explanation, `❓` question. There are no other emoji.
- Questions come **one at a time**, and each one shows the code (or evidence) it is about. The A–D options are printed as text here; in Claude Code they appear as a selection list through `AskUserQuestion`, with a free-text box for `don't know`, `hint` or any question.
- Stages are chapters: most of a stage message is the explanation, and the question at the end can be answered from that explanation alone. The last demo shows one.

For full multi-turn walkthroughs (stages, wrong answer → diagnosis → tutorial → return, sub-quests, save, boss, clear report) see [`example-session.ko.md`](../skills/review-nyangi/references/example-session.ko.md) and [`example-session.en.md`](../skills/review-nyangi/references/example-session.en.md). Knowledge quests are described in [`knowledge-quests.md`](../skills/review-nyangi/references/knowledge-quests.md).

## Contents
- 🇰🇷 Korean · knowledge quest from attached notes, first turn
- 🇯🇵 Japanese · repo quest, first turn
- 🇺🇸 English · question quest, first turn
- 🇰🇷 Korean · repo quest (C# WPF), first turn
- 🇰🇷 Korean · change quest (PR diff), first turn
- 🇰🇷 Korean · resume from a save block with an open sub-quest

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
정찰: 첨부 노트 `water-treatment-notes.md` (7개 절 + 한 줄 요약) · 이 노트를 근거로 진행하고, 노트에 없는 내용은 출처나 "일반 지식"이라고 표시한다냥 · 세계관: 냥이네 대청소 (흩날리는 먼지를 물로 엉기게 하고, 뭉치로 키우고, 쓸어 담고, 닦고, 살균하는 순서) · 택배: 강에서 막 들어온 물방울 하나
1. 받아서 섞기: 착수정과 응집제 혼화
2. 뭉치 키워 가라앉히기: 플록 형성과 침전
3. 걸러서 지키기: 여과, 소독, 공급
보스: 흐린 물 미스터리 · 다음 퀘스트 후보: 침전지 슬러지는 어디로 가나, 고도정수처리(오존·활성탄)
명령어: 힌트 · 맵 · 세이브 · 스킵 · 난이도 업/다운 · 정답만 · 언어 <언어> · 냥체 풀/살짝/끄기 · 궁금한 건 언제든 물어보라냥 (서브 퀘스트가 열린다냥)

❓ 레벨 테스트 1/3  (`모름`도 괜찮다냥)
노트의 한 줄 요약이다냥. 이 공정 전체의 큰 목적에 가장 가까운 건 뭐냥?
> 원수 → (빠르게 섞어) 입자 전하 중화 → (천천히 섞어) 플록 키우기 → 가라앉히기 → 걸러내기 → 소독 → 저장·공급
> — `water-treatment-notes.md` 「한 줄 요약」

A. 물의 온도를 일정하게 맞추기
B. 물맛을 달게 바꾸기
C. 물을 빠르게 많이 퍼 올리기
D. 탁한 입자와 병원성 미생물을 없애 마실 수 있는 물로 만들기
````

---

## 🇯🇵 Japanese · repo quest, first turn

**User**

> レビューにゃんこ、order-api がどう動いているのか段階的に理解したいです。
>
> Input files: order-api/

**Review-Nyangi**

````markdown
> 🐾 レビューにゃんこ登場だにゃ！今日探検するのは `order-api` だにゃ。

📍 クエストマップ「食券1枚の旅」
偵察：Python · FastAPI · Pydantic v2 · メモリ保存 · エントリーポイント `app/main.py` · 世界観：ラーメン屋の食券機（食券がカウンターに届いて、確認・会計・保管を経てレシートになって出ていく）
1. 入口：ルーティングと食券のチェック
2. 担当スタッフ：依存性注入とサービス
3. 金額が決まる場所：小計とクーポン割引
4. 保存して返す：リポジトリとレスポンス
ボス：食券大追跡 · 次のクエスト候補：注文照会の流れ、クーポン照会の流れ
コマンド：ヒント · マップ · セーブ · スキップ · レベルアップ/ダウン · 言語 <コード> · 猫語 全開/控えめ/オフ · 気になることはいつでも聞いてにゃ（サブクエストが始まるにゃ）

❓ レベルテスト 1/3（わからなければ `わからない` でOKだにゃ）
このレポは下のように router → service → repository へ仕事を渡してるにゃ。こう分ける一番の理由はどれにゃ？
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
Recon: Python · FastAPI · 3 files on the path (`app/schemas.py`, `app/services/order_service.py`, `app/repositories/coupon_repo.py`) · World: the Pizza Place (a coupon code clipped to the order slip travels past the register until it turns into money off)
1. From the slip to the binder: where the code rides and how it is looked up
2. Turning a code into money off: the discount line and what it subtracts from
Boss: answer your own question
Commands: `hint` · `map` · `save` · `skip` · `level up/down` · `answer only` · `lang <code>` · `cat full/light/off` · ask anything anytime-nya (it opens a sub-quest)

❓ Level test 1/2  (`?` is fine if you're nyot sure)
What does the `coupon_code` line below mean-nya?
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
정찰: C# · .NET 8 · WPF · 직접 만든 MVVM(`ViewModelBase`, `RelayCommand`) · 진입점 `App.xaml.cs`의 `OnStartup` · 세계관: 냥냥 방송국 (시청자가 보낸 사연 문자(관경·유량)가 접수되고, 계산실을 거쳐 생방송 자막(유속)으로 뜨기까지)
1. 방송국과 화면 연결: 시작 시 ViewModel을 화면에 붙이기
2. 사연 접수와 방송 버튼: 입력 바인딩과 계산 명령
3. 계산실: 유속 계산 서비스
4. 생방송 자막: 결과가 화면에 뜨기까지(변경 알림)
보스: 자막 대추적 · 다음 퀘스트 후보: 숫자가 아닌 값을 넣었을 때의 흐름, 계산 버튼이 켜지고 꺼지는 흐름
명령어: 힌트 · 맵 · 세이브 · 스킵 · 난이도 업/다운 · 궁금한 건 언제든 물어보라냥 (서브 퀘스트가 열린다냥)

❓ 레벨 테스트 1/3  (`모름`도 괜찮다냥)
이 프로젝트의 화면(XAML)은 값을 직접 갖지 않고, 아래처럼 `MainViewModel`에 연결돼 있다냥. MVVM에서 ViewModel의 역할로 가장 알맞은 건 뭐냥?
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

📍 퀘스트 맵 「쿠폰 창구 리모델링」
정찰: Python · FastAPI · 변경 파일 1개 `app/services/order_service.py` (+10 / −1) · 커밋 "fix: reject expired coupons, add min order and discount cap" · 세계관: 냥냥 카페 쿠폰 창구 (주문서에 붙은 쿠폰이 창구에 도착해 할인 금액으로 바뀌기까지, 새로 생긴 검문소들)
1. 브리핑과 유통기한 검사대: 왜 고쳤고, 만료 쿠폰은 어떻게 막히나
2. 문턱과 상한선: 최소 주문 금액과 할인 상한
보스: 파급효과 추적과 리뷰어 되기 · 다음 퀘스트 후보: 주문 생성 전체 흐름(레포 퀘스트), 쿠폰 조회 API 흐름
명령어: 힌트 · 맵 · 세이브 · 스킵 · 난이도 업/다운 · 궁금한 건 언제든 물어보라냥 (서브 퀘스트가 열린다냥)

❓ 레벨 테스트 1/3  (`모름`도 괜찮다냥)
이번 PR은 서비스 계층 안에서 아래처럼 예외를 던진다냥. 이렇게 `raise`하면 어떻게 되냥?
```python
# app/services/order_service.py:42-43 (변경 후)
        if coupon.expires_at < datetime.now():
            raise HTTPException(status_code=400, detail="coupon expired")
```
A. 서비스 함수만 끝나고 라우터는 정상 응답(201)을 보낸다
B. 예외가 라우터를 거쳐 위로 올라가고, FastAPI가 400 응답으로 바꿔서 돌려준다
C. 서버가 재시작된다
D. 예외는 무시되고 다음 줄이 실행된다
````

---

## 🇰🇷 Korean · resume from a save block with an open sub-quest

This one shows a full stage-style message: talk, status, explanation (with the code walk and takeaway), then one question that the explanation alone lets you answer.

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
>   [ ] BOSS 주문서 대추적
> retried: 1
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
- STAGE 1 주문이 들어오는 길: 주문서는 `/orders` 창구로 들어오고, 규칙에 어긋나면 422로 바로 반송되며 함수는 실행조차 안 된다냥.
- STAGE 2 일을 맡을 직원: `Depends` 이야기를 하다가 `lru_cache`가 궁금해져서 서브 퀘스트로 들어왔었다냥.

📍 서브 퀘스트 · 「`lru_cache`는 왜 붙어 있냥?」 · 메인 STAGE 2 ⏸ │ 서브 S1 ▶ · 내 질문에 답하기
(바로 답만 듣고 싶으면 `정답만`이라고 하라냥)

📖 설명
`@lru_cache`는 함수가 처음 실행됐을 때의 결과를 기억해 두었다가, 같은 인자로 다시 불리면 실행하지 않고 기억해 둔 걸 돌려주는 장식이다냥. `get_order_repo`는 인자가 없으니, 붙어 있으면 앱이 도는 동안 언제 불러도 **같은** `OrderRepository` 하나가 나온다냥. 이게 중요한 이유는 주문이 DB가 아니라 저장소 객체 안의 딕셔너리(메모리)에 적히기 때문이다냥. 손님이 올 때마다 장부를 새 공책으로 바꾼다면, 어제 적은 주문이 오늘 공책에는 없을 거다냥.

**코드에서 보면** `app/deps.py:10-12`, `app/repositories/order_repo.py:9-10`
```python
@lru_cache                                   # ← 1
def get_order_repo() -> OrderRepository:
    return OrderRepository()
def __init__(self) -> None:
    self._orders: dict[str, Order] = {}      # ← 2
```
1이 "처음 만든 걸 기억해 둬"라는 표시이고, 2가 주문이 실제로 적히는 공책이다냥.

**정리**
- `lru_cache` + 인자 없음 = 앱 전체에서 저장소 하나.
- 주문은 그 저장소 안 딕셔너리(메모리)에만 있다냥.

❓ 문제 (예측형)
`@lru_cache`를 지운 상태에서 주문을 하나 만들고, 그 `order_id`로 `GET /orders/{id}`를 부르면 어떻게 되냥?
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
