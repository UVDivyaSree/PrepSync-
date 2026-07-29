from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.models.user import User
from app.models.otp import OTP
from app.routers.auth import router as auth_router
from app.routers.users import router as users_router
from app.models.resume import Resume
from app.routers.resume import router as resume_router
from app.models.job_description import JobDescription
from app.routers.job_description import router as jd_router
from app.routers.ai import router as ai_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PrepSync API",
    version="1.0.0",
    description="AI Powered Hiring Readiness Platform"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(resume_router)
app.include_router(jd_router)
app.include_router(ai_router)

@app.get("/")
def root():
    return {"message": "Welcome to PrepSync!"}