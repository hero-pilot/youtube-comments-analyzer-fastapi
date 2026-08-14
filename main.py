from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Settings
from dotenv import load_dotenv

load_dotenv()


settings = Settings()
app = FastAPI(title= "Youtube-comments-analyzer")
app.add_middleware(
    CORSMiddleware, allow_origins=settings.frontend_url,
    allow_credentials=True, allow_methods="*",allow_headers="*")
