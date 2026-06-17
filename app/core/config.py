from pydantic_settings import BaseSettings
import os, sys
from dotenv import load_dotenv

BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
load_dotenv(os.path.join(BASE_DIR, ".env"))
sys.path.append(BASE_DIR)

print("URL_BASE: ", BASE_DIR)


class Settings(BaseSettings):

    USE_ENBEDDINGS: bool = False
    KB_URL: str = ""
    LLM_PROVIDER: str = ""
    LLM_MODEL: str = ""
    LLM_API_KEY: str = ""
    LLM_BASE_URL: str = ""


settings = Settings()

print("USER_EMBEDDING: ", settings.USE_ENBEDDINGS)
