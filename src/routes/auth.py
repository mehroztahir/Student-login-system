from fastapi import APIRouter, HTTPException
from src.schemas.auth import UserSignup, UserLogin, UserResponse
from src.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])
auth_service = AuthService()

@router.post("/signup", response_model=UserResponse)
def signup(user: UserSignup):
    try:
        return auth_service.signup(user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # Catch CSV or other errors
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")

@router.post("/login", response_model=UserResponse)
def login(user: UserLogin):
    logged_in = auth_service.login(user.username, user.password)
    if not logged_in:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return logged_in
