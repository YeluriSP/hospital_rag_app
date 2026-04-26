import firebase_admin
from firebase_admin import credentials, auth

# Initialize once
if not firebase_admin._apps:
    cred = credentials.Certificate("firebase_key.json")
    firebase_admin.initialize_app(cred)


def verify_token(id_token: str):
    try:
        decoded = auth.verify_id_token(id_token)
        return decoded
    except Exception as e:
        print("Token verification failed:", e)
        return None


def get_user_role(email: str):
    if "doctor" in email:
        return "doctor"
    elif "board" in email:
        return "board"
    else:
        return "user"

