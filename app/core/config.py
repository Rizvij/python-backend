import os
from dotenv import load_dotenv

load_dotenv()

os.environ.get("SUPABASE_URL"),
os.environ.get("SUPABASE_PUBLISHABLE_KEY")