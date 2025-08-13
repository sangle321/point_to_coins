from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User
from app.schemas.user import UserCreate
from app.auth.utils import get_password_hash

class UserService:
    @staticmethod
    def create_user(db: Session, user: UserCreate) -> User:
        """Create a new user"""
        # Check if username already exists
        db_user = db.query(User).filter(User.username == user.username).first()
        if db_user:
            raise HTTPException(status_code=400, detail="Username already registered")
        
        # Hash password and create user
        hashed_password = get_password_hash(user.password)
        new_user = User(
            username=user.username,
            hashed_password=hashed_password,
            ethereum_address=user.ethereum_address
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> User | None:
        """Get user by username"""
        return db.query(User).filter(User.username == username).first()
    
    @staticmethod
    def add_points(db: Session, user: User, points: float) -> User:
        """Add points to user account"""
        user.points += points
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def deduct_points(db: Session, user: User, points: float) -> User:
        """Deduct points from user account"""
        if user.points < points:
            raise HTTPException(status_code=400, detail="Not enough points")
        
        user.points -= points
        db.commit()
        db.refresh(user)
        return user
