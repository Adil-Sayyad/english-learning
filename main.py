from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.router import words_api

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(words_api.router, prefix="/v1/api", tags=["Words API"])

@app.get("/")
async def root():
    return {"message": "Welcome to the English Learning API"}
