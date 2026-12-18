import sqlite3
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

DB_PATH = Path(__file__).parent / "app.db"
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])

class LoginInfo(BaseModel):
    """Represents the credentials supplied for authentication. Defines username and password needed to identify a user and verify access.
    """
    username: str
    password: str
class SignupInfo(BaseModel):
    """Represents the information required for user registration. Defines username, password, email, and department needed to create a new user account.
    """
    username: str
    password: str
    email: str
    department: str
def get_db():
    """Loads stored user records for authentication. Returns empty mapping when no user file exists. """
    conn = sqlite3.connect(DB_PATH) #opens database file
    conn.row_factory = sqlite3.Row
    return conn
    
@app.post("/login") 
def login(c: LoginInfo):
    conn = get_db()
    row = conn.execute("SELECT password FROM users WHERE userId = ?", (c.username,)).fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="No account found for this username. Signup to create an account.")
    if row["password"] != c.password:
        raise HTTPException(status_code=401, detail="Wrong password. Please try again.")
    return {"ok": True}

"""Change so when signup clicked, asks for username, gmail, password, and department, then stores it in SQLite table
and then when signup is clicked, bring to page that displays all users"""
@app.post("/signup") 
def signup(s: SignupInfo):
    if not all(v.strip() for v in (s.username, s.password, s.email, s.department)):
        raise HTTPException(status_code=400, detail="All fields are required")
    conn = get_db()
    row = conn.execute("SELECT 1 FROM users WHERE userId = ?", (s.username,)).fetchone()
    if row is not None:
        raise HTTPException(status_code=400, detail="Username already taken. Sign up with a different username.")
    conn.execute("INSERT INTO users (userId, password, email, department) VALUES (?, ?, ?, ?)", (s.username, s.password, s.email, s.department))
    conn.commit()
    conn.close()
    return {"ok": True}

@app.get("/users")
def get_users():
    conn = get_db()
    rows = conn.execute("SELECT userId, department, email FROM users ORDER BY CASE UPPER(department) WHEN 'CS' THEN 1 WHEN 'CSEN' THEN 1 WHEN 'ECEN' THEN 2 ELSE 3 END").fetchall()
    conn.close()
    return [{"username": r["userId"], "email": r["email"], "department": r["department"]} for r in rows]