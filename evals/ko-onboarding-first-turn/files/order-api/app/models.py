from dataclasses import dataclass, field
from datetime import datetime
import uuid


MENU_PRICES = {"americano": 4500, "latte": 5000, "cookie": 3000}


@dataclass
class Order:
    customer_id: str
    lines: list[tuple[str, int]]
    subtotal: int
    discount: int
    order_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    status: str = "PLACED"
    created_at: datetime = field(default_factory=datetime.now)

    @property
    def total(self) -> int:
        return self.subtotal - self.discount


@dataclass
class Coupon:
    code: str
    percent: int
    expires_at: datetime
