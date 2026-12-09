from fastapi import HTTPException

from app.models import MENU_PRICES, Order
from app.repositories.coupon_repo import CouponRepository
from app.repositories.order_repo import OrderRepository
from app.schemas import OrderCreate


class OrderService:
    def __init__(self, orders: OrderRepository, coupons: CouponRepository) -> None:
        self.orders = orders
        self.coupons = coupons

    async def place_order(self, req: OrderCreate) -> Order:
        lines = []
        subtotal = 0
        for item in req.items:
            price = MENU_PRICES.get(item.menu_id)
            if price is None:
                raise HTTPException(status_code=404, detail=f"unknown menu: {item.menu_id}")
            lines.append((item.menu_id, item.quantity))
            subtotal += price * item.quantity

        discount = await self._discount_for(req.coupon_code, subtotal)

        order = Order(customer_id=req.customer_id, lines=lines,
                      subtotal=subtotal, discount=discount)
        return await self.orders.save(order)

    async def _discount_for(self, code: str | None, subtotal: int) -> int:
        if not code:
            return 0
        coupon = await self.coupons.find(code)
        if coupon is None:
            raise HTTPException(status_code=400, detail="invalid coupon")
        return subtotal * coupon.percent // 100
