from fastapi import FastAPI
from src.routes import students, auth  # imports from src folder

app = FastAPI(title="School Management API with Auth & CRUD")

# Include routers
app.include_router(auth.router)
app.include_router(students.router)

@app.get("/")
def root():
    return {"message": "Welcome to School Management API"}
