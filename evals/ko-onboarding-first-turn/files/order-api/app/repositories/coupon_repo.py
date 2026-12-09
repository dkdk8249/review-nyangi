from datetime import datetime, timedelta

from app.models import Coupon


class CouponRepository:
    def __init__(self) -> None:
        self._coupons = {
            "WELCOME10": Coupon("WELCOME10", 10, datetime.now() + timedelta(days=30)),
            "OLD50": Coupon("OLD50", 50, datetime.now() - timedelta(days=1)),
        }

    async def find(self, code: str) -> Coupon | None:
        return self._coupons.get(code)
