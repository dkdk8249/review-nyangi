import asyncio

from app.models import Order


class OrderRepository:
    """In-memory store. Swap with a DB-backed repo later."""

    def __init__(self) -> None:
        self._orders: dict[str, Order] = {}
        self._lock = asyncio.Lock()

    async def save(self, order: Order) -> Order:
        async with self._lock:
            await asyncio.sleep(0.01)  # pretend DB latency
            self._orders[order.order_id] = order
        return order

    async def get(self, order_id: str) -> Order | None:
        return self._orders.get(order_id)
