from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.auth.utils import get_current_user
from app.models.user import User
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/earn_points")
def earn_points(
    points: float, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    """Earn points for the current user"""
    updated_user = UserService.add_points(db, current_user, points)
    return {
        "msg": f"Earned {points} points", 
        "total_points": updated_user.points
    }

@router.get("/profile")
def get_user_profile(current_user: User = Depends(get_current_user)):
    """Get current user profile"""
    return {
        "id": current_user.id,
        "username": current_user.username,
        "ethereum_address": current_user.ethereum_address,
        "points": current_user.points
    }
