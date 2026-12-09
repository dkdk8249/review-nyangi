from fastapi import APIRouter, Depends, HTTPException

from app.deps import get_order_service
from app.schemas import OrderCreate, OrderOut
from app.services.order_service import OrderService

router = APIRouter()


@router.post("", response_model=OrderOut, status_code=201)
async def create_order(
    req: OrderCreate,
    service: OrderService = Depends(get_order_service),
) -> OrderOut:
    order = await service.place_order(req)
    return OrderOut(
        order_id=order.order_id,
        subtotal=order.subtotal,
        discount=order.discount,
        total=order.total,
        status=order.status,
    )


@router.get("/{order_id}", response_model=OrderOut)
async def get_order(
    order_id: str,
    service: OrderService = Depends(get_order_service),
) -> OrderOut:
    order = await service.orders.get(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="order not found")
    return OrderOut(order_id=order.order_id, subtotal=order.subtotal,
                    discount=order.discount, total=order.total, status=order.status)
