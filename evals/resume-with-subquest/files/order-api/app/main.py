from fastapi import FastAPI

from app.routers import orders, coupons

app = FastAPI(title="order-api")

app.include_router(orders.router, prefix="/orders", tags=["orders"])
app.include_router(coupons.router, prefix="/coupons", tags=["coupons"])
