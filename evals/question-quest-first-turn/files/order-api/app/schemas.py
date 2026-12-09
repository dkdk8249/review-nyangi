from pydantic import BaseModel, Field


class OrderItemIn(BaseModel):
    menu_id: str
    quantity: int = Field(gt=0, le=20)


class OrderCreate(BaseModel):
    customer_id: str
    items: list[OrderItemIn] = Field(min_length=1)
    coupon_code: str | None = None


class OrderOut(BaseModel):
    order_id: str
    subtotal: int
    discount: int
    total: int
    status: str
