# Point to Coin Converter

An application that allows users to convert points into coins on Ethereum’s Sepolia network.

## Directory Structure

```
point_to_coins/
├── app/
│   ├── __init__.py
│   ├── api/                    # API routes
│   │   ├── __init__.py
│   │   ├── auth_routes.py       # Authentication endpoints
│   │   ├── user_routes.py       # User management endpoints
│   │   └── conversion_routes.py # Point conversion endpoints
│   ├── auth/                    # Authentication utilities
│   │   ├── __init__.py
│   │   └── utils.py
│   ├── config/                  # Configuration settings
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── database/                # Database configuration
│   │   ├── __init__.py
│   │   └── connection.py
│   ├── models/                  # Database models
│   │   ├── __init__.py
│   │   └── user.py
│   ├── schemas/                 # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── conversion.py
│   │   └── user.py
│   ├── services/                # Business logic
│   │   ├── __init__.py
│   │   ├── conversion_service.py
│   │   └── user_service.py
│   └── utils/                   # Utility functions
│       ├── __init__.py
│       └── web3_utils.py
├── main.py                      # Main application entry point
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd point_to_coins
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file:**
   ```bash
   # Create a .env file with the following environment variables
   APP_PRIVATE_KEY=your_private_key_here
   SECRET_KEY=your_secret_key_here
   SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_INFURA_PROJECT_ID
   ```

5. **Run the application:**
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

### Authentication
- `POST /auth/register` – Register a new user
- `POST /auth/token` – Login and retrieve an access token

### Users
- `POST /users/earn_points` – Earn points (requires authentication)
- `GET /users/profile` – View profile information (requires authentication)

### Conversion
- `POST /conversion/convert` – Convert points to ETH (requires authentication)
- `GET /conversion/rate` – View the current conversion rate

### System
- `GET /` – Root endpoint
- `GET /health` – Health check
- `GET /docs` – API documentation (Swagger UI)

## Usage

1. **Register a new account:**
   ```bash
   curl  -X POST "http://localhost:8000/auth/register"\
         -H "Content-Type: application/json"\
         -d '{"username": "user1", "password": "password123", "ethereum_address": "0x..."}'
   ```

2. **Login:**
   ```bash
   curl  -X POST "http://localhost:8000/auth/token"\
         -H "Content-Type: application/x-www-form-urlencoded"\
         -d "username=user1&password=password123"
   ```

3. **Earn points:**
   ```bash
   curl  -X POST "http://localhost:8000/users/earn_points?points=100"\
         -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
   ```

4. **Convert points to ETH:**
   ```bash
   curl  -X POST "http://localhost:8000/conversion/convert"\
         -H "Authorization: Bearer YOUR_ACCESS_TOKEN"\
         -H "Content-Type: application/json"\
         -d '{"points_to_convert": 50}'
   ```

## Configuration

### Environment Variables
- `APP_PRIVATE_KEY`: Application’s private key to send ETH
- `SECRET_KEY`: Secret key for JWT tokens
- `SEPOLIA_RPC_URL`: Sepolia RPC endpoint URL

### Conversion Rate
- Default: 1 point = 0.001 ETH
- Can be changed in `app/config/settings.py`

## Notes

- The application uses the Sepolia testnet
- Requires an Infura project ID or other RPC endpoint
- Requires a private key with ETH to send transactions
- Uses SQLite as the default database (can be changed to PostgreSQL/MySQL)
