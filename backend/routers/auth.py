from fastapi import APIRouter,HTTPException,status
from pydantic import BaseModel
from prisma_client import prisma
import bcrypt

router = APIRouter(prefix="/api/auth",tags=["auth"])

class LoginRequest(BaseModel):
    username:str
    password:str

class SignupRequest(BaseModel):
    name: str | None = None
    email: str
    password: str

@router.post("/signup")
async def signup(data: SignupRequest):
    if len(data.password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")

    existing = await prisma.user.find_first(
        where={"OR": [{"username": data.email}, {"email": data.email}]}
    )
    if existing:
        raise HTTPException(status_code=409, detail="An account with this email already exists")

    hashed = bcrypt.hashpw(data.password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    user = await prisma.user.create(
        data={
            "username": data.email,
            "email": data.email,
            "password": hashed,
            "role": "student",
            "studentId": data.name,
        }
    )
    return {"id": user.id, "username": user.username, "role": user.role, "email": user.email}

@router.post("/verify")
async def verifyCredentials(cred:LoginRequest):
    user = await prisma.user.find_unique(
        where={
            "username":cred.username
        }
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
        
    password = cred.password.encode("utf-8")
    hash = user.password.encode("utf-8")
    
    if not bcrypt.checkpw(password,hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    return {
        "id":user.id,
        "username":user.username,
        "role":user.role,
        "department":user.department,
        "email":user.email
    }
