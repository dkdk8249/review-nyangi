from fastapi import APIRouter, HTTPException

from app.deps import get_coupon_repo

router = APIRouter()


@router.get("/{code}")
async def get_coupon(code: str):
    coupon = await get_coupon_repo().find(code)
    if coupon is None:
        raise HTTPException(status_code=404, detail="coupon not found")
    return {"code": coupon.code, "percent": coupon.percent, "expires_at": coupon.expires_at}
