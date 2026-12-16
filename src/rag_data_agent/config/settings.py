from pathlib import Path
import os
from dotenv import load_dotenv
ROOT_DIR=Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR/".env",override=True)


groq_api_key=os.getenv("GROQ_API_KEY")