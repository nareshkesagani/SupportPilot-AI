
from fastapi import FastAPI, HTTPException, Depends
import logging

from app.db import get_db_connection
from app.routes.auth import router as auth_router
from app.routes.tickets import router as tickets_router
from app.routes.messages import router as messages_router
from app.auth import get_current_user
from app.auth import require_roles

# FastAPI setup
app = FastAPI(
    title="SupportPilot AI",
    description="AI-powered customer support platform",
    version="1.0.0"
)

# Register routers
app.include_router(auth_router)
app.include_router(tickets_router)
app.include_router(messages_router)


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to SupportPilot AI"}


# Health endpoint
@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "SupportPilot AI backend is running!"
    }


# Current user endpoint
@app.get("/me")
def read_current_user(current_user: dict = Depends(get_current_user)):
    return {
        "status": "success",
        "user": current_user
    }


# Customer access test
@app.get("/customer-test")
def customer_test(
    current_user: dict = Depends(require_roles("customer"))
):
    return {"message": "Customer access granted"}


# Staff access test
@app.get("/staff-test")
def staff_test(
    current_user: dict = Depends(
        require_roles("support_team", "support_lead")
    )
):
    return {"message": "Staff access granted"}
