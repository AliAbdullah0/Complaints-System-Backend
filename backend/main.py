from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prisma_client import connect_db,disconnect_db
import os
from routers import auth,complaints,lookups,reports,analysis
from dotenv import load_dotenv

load_dotenv()

FRONTEND_URL = os.getenv("FRONTEND_URL","http://localhost:3000")

app = FastAPI(
    title="University Feedback system API",
    description="API Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.on_event("startup")
async def startup():
    await connect_db()
    print("Database_connected")
    
@app.on_event("shutdown")
async def shutdown():
    await disconnect_db()
    print("db disconnected")
    
@app.get("/")
async def root():
    return {
        "message":"University feedback api",
        status:"running"
    }
    
@app.get("/health")
async def healthCheck():
    return {"status":"healthy"}

# Include routers
app.include_router(auth.router)
app.include_router(complaints.route)
app.include_router(lookups.route)
app.include_router(reports.route)
app.include_router(analysis.route)