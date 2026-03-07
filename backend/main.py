from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.prediction_route import router

app = FastAPI(
    title="Sepsis Prediction API",
    description="Fairness-Aware Sepsis Prediction System"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Sepsis Prediction API running"}