from src.utils.csv_handler import CSVHandler
from src.schemas.student import StudentCreate
from src.services.auth_service import AuthService
from typing import List, Dict, Optional

STUDENT_COLUMNS = ["id", "name", "student_class", "marks"]

class StudentService:
    def __init__(self, auth_service: AuthService):
        self.csv_handler = CSVHandler("data/students.csv", STUDENT_COLUMNS)
        self.auth_service = auth_service

    def verify_user(self, token: str):
        user = self.auth_service.verify_token(token)
        if not user:
            raise PermissionError("Invalid or missing token")
        return user

    def get_all_students(self, token: str) -> List[Dict]:
        self.verify_user(token)
        df = self.csv_handler.read()
        return df.to_dict(orient='records')

    def add_student(self, token: str, student: StudentCreate) -> Dict:
        self.verify_user(token)
        df = self.csv_handler.read()
        new_id = 1 if df.empty else df['id'].max() + 1
        new_student = {
            "id": new_id,
            "name": student.name,
            "student_class": student.student_class,
            "marks": student.marks
        }
        df = df.append(new_student, ignore_index=True)
        self.csv_handler.write(df)
        return new_student

    def update_marks(self, token: str, student_id: int, marks: int) -> Optional[Dict]:
        self.verify_user(token)
        df = self.csv_handler.read()
        if student_id not in df['id'].values:
            return None
        df.loc[df['id'] == student_id, 'marks'] = marks
        self.csv_handler.write(df)
        return df[df['id'] == student_id].iloc[0].to_dict()

    def delete_student(self, token: str, student_id: int) -> bool:
        self.verify_user(token)
        df = self.csv_handler.read()
        if student_id not in df['id'].values:
            return False
        df = df[df['id'] != student_id]
        self.csv_handler.write(df)
        return True
