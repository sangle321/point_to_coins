import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./users.db"
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "DEV")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Web3 Configuration
    SEPOLIA_RPC_URL: str = os.getenv("SEPOLIA_RPC_URL", "")
    APP_PRIVATE_KEY: str = os.getenv("APP_PRIVATE_KEY", "")
    
    # Conversion Rate
    CONVERSION_RATE: float = 0.001  # 1 point = 0.001 ETH
    
    # Chain Configuration
    CHAIN_ID: int = 11155111  # Sepolia Chain ID
    GAS_PRICE_GWEI: str = "50"
    
    class Config:
        env_file = ".env"

settings = Settings()
