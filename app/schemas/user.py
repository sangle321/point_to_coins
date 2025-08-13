from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str
    ethereum_address: str

class UserResponse(BaseModel):
    id: int
    username: str
    ethereum_address: str
    points: float
    
    class Config:
        from_attributes = True
