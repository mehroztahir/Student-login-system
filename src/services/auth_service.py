from src.utils.csv_handler import CSVHandler
from src.schemas.auth import UserSignup
import hashlib
import uuid
from typing import Dict, Optional
import pandas as pd

USERS_COLUMNS = ["id", "username", "email", "password", "token"]

class AuthService:
    def __init__(self):
        self.csv_handler = CSVHandler("data/users.csv", USERS_COLUMNS)

    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def signup(self, user: UserSignup) -> Dict:
        df = self.csv_handler.read()

        # Check for duplicates
        if not df.empty:
            if user.username in df['username'].values:
                raise ValueError("Username already exists")
            if user.email in df['email'].values:
                raise ValueError("Email already exists")

        new_id = 1 if df.empty else int(df['id'].max()) + 1
        token = str(uuid.uuid4())

        new_user = {
            "id": new_id,
            "username": user.username,
            "email": user.email,
            "password": self.hash_password(user.password),
            "token": token
        }

        df = pd.concat([df, pd.DataFrame([new_user])], ignore_index=True)
        self.csv_handler.write(df)

        return {"id": new_id, "username": user.username, "email": user.email, "token": token}

    def login(self, username: str, password: str) -> Optional[Dict]:
        df = self.csv_handler.read()
        if df.empty or username not in df['username'].values:
            return None

        user_row = df[df['username'] == username].iloc[0]
        if user_row['password'] != self.hash_password(password):
            return None

        # generate new token
        token = str(uuid.uuid4())
        df.loc[df['username'] == username, 'token'] = token
        self.csv_handler.write(df)

        return {"id": user_row["id"], "username": user_row["username"], "email": user_row["email"], "token": token}
