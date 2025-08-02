from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.eda_agent import router as eda_router

app = FastAPI(title="Conversational EDA Agent")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(eda_router)
