from supabase import create_client , Client
from core.config import SUPABASE_URL , SUPABASE_PUBLISHABLE_KEY

if not SUPABASE_URL or not SUPABASE_PUBLISHABLE_KEY:
    raise RuntimeError("subase url or supabase key is not set")


supabase : Client = create_client(SUPABASE_URL , SUPABASE_PUBLISHABLE_KEY)

