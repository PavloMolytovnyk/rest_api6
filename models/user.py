from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str):
    return pwd_context.hash(password)

fake_users = {
    "admin": {
        "username": "admin",
        "password": get_password_hash("1234")
    }
}