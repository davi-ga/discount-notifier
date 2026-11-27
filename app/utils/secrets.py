import os
import requests
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

EVOLUTION_URL = os.getenv("EVOLUTION_URL")
EVOLUTION_API_KEY = os.getenv("EVOLUTION_API_KEY")
EVOLUTION_INSTANCE_TOKEN = os.getenv("EVOLUTION_INSTANCE_TOKEN")
EVOLUTION_INSTANCE_NAME = os.getenv("EVOLUTION_INSTANCE_NAME")
EVOLUTION_PROMOTION_GROUP = os.getenv("EVOLUTION_PROMOTION_GROUP")
FILTERED_ITENS = os.getenv("FILTERED_ITENS")
EVOLUTION_WARNING_GROUP = os.getenv("EVOLUTION_WARNING_GROUP")
