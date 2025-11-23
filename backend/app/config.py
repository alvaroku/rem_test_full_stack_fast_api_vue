import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "")
RISKY_EMAIL_DOMAINS = ["falso.com", "tempmail.com"]
RESTRICTED_COUNTRIES = ["Corea", "Iran", "Cuba"]
MIN_DOCUMENT_NUMBER_LENGTH = 6
