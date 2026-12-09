# order-api

카페 주문 API. 주문을 받아 금액을 계산하고(쿠폰 할인 포함) 저장한 뒤 영수증을 돌려준다.

- `POST /orders` 주문 생성
- `GET /orders/{order_id}` 주문 조회
- `GET /coupons/{code}` 쿠폰 조회
