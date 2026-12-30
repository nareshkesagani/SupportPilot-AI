
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth import router as auth_router
from app.routes.tickets import router as tickets_router
from app.routes.messages import router as messages_router
from app.auth import get_current_user, require_roles

# Create FastAPI application
app = FastAPI(
    title="SupportPilot AI",
    description="AI-powered customer support platform",
    version="1.0.0"
)

# Allow communication with the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers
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
def read_current_user(
    current_user: dict = Depends(get_current_user)
):
    return {
        "status": "success",
        "user": current_user
    }


# Customer access endpoint
@app.get("/customer-test")
def customer_test(
    current_user: dict = Depends(require_roles("customer"))
):
    return {"message": "Customer access granted"}


# Staff access endpoint
@app.get("/staff-test")
def staff_test(
    current_user: dict = Depends(
        require_roles("support_team", "support_lead")
    )
):
    return {"message": "Staff access granted"}
