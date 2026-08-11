import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///jarvis.db")
    ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY")  # Generate with: python -c 'from cryptography.fernet import Fernet; print(Fernet.generate_key())'
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
settings = Settings()
