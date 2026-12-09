from functools import lru_cache

from fastapi import Depends

from app.repositories.coupon_repo import CouponRepository
from app.repositories.order_repo import OrderRepository
from app.services.order_service import OrderService


@lru_cache
def get_order_repo() -> OrderRepository:
    return OrderRepository()


@lru_cache
def get_coupon_repo() -> CouponRepository:
    return CouponRepository()


def get_order_service(
    orders: OrderRepository = Depends(get_order_repo),
    coupons: CouponRepository = Depends(get_coupon_repo),
) -> OrderService:
    return OrderService(orders, coupons)
