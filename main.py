from fastapi import FastAPI
from app.api import auth_routes, user_routes, conversion_routes

# Create FastAPI app
app = FastAPI(
    title="Point to Coin Converter on Sepolia Testnet",
    description="Ứng dụng cho phép người dùng chuyển đổi điểm sang coins trên mạng Sepolia của Ethereum.",
    version="1.0.0"
)

# Include routers
app.include_router(auth_routes.router)
app.include_router(user_routes.router)
app.include_router(conversion_routes.router)

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Point to Coin Converter API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
