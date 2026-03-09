import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Store environment-based settings used by the test project."""
    base_url = os.getenv("BASE_URL", "https://dummyjson.com")


# Keep one simple settings entry point for the rest of the code.
settings = Settings
