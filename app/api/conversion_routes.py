from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.auth.utils import get_current_user
from app.models.user import User
from app.schemas.conversion import ConversionRequest, ConversionResponse
from app.services.conversion_service import ConversionService

router = APIRouter(prefix="/conversion", tags=["conversion"])

@router.post("/convert", response_model=ConversionResponse)
def convert_points(
    request: ConversionRequest, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    """Convert points to ETH"""
    try:
        result = ConversionService.convert_points_to_eth(db, current_user, request)
        return ConversionResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/rate")
def get_conversion_rate():
    """Get current conversion rate"""
    rate = ConversionService.get_conversion_rate()
    return {"conversion_rate": rate, "description": "1 point = 0.001 ETH"}
