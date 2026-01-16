from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import sqlite3
from datetime import datetime

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# ---------- DATABASE SETUP ----------
def get_db():
    conn = sqlite3.connect("complaints.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create table if not exists
conn = get_db()
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    complaint TEXT,
    status TEXT,
    date TEXT
)
""")
conn.commit()
conn.close()

# ---------- HOME / SUBMIT PAGE ----------
@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "success": False}
    )

@app.post("/", response_class=HTMLResponse)
def submit_complaint(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    complaint: str = Form(...)
):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO complaints (name, email, complaint, status, date) VALUES (?, ?, ?, ?, ?)",
        (
            name,
            email,
            complaint,
            "Pending",
            datetime.now().strftime("%Y-%m-%d")
        )
    )

    conn.commit()
    conn.close()

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "success": True}
    )

# ---------- TRACK PAGE ----------
@app.get("/track", response_class=HTMLResponse)
def track_page(request: Request):
    return templates.TemplateResponse(
        "track.html",
        {"request": request, "result": None}
    )

from fastapi.responses import RedirectResponse

@app.post("/")
def submit_complaint(
    name: str = Form(...),
    email: str = Form(...),
    complaint: str = Form(...)
):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO complaints (name, email, complaint, status, date) VALUES (?, ?, ?, ?, ?)",
        (name, email, complaint, "Pending", datetime.now().strftime("%Y-%m-%d"))
    )

    conn.commit()
    conn.close()

    return RedirectResponse(url="/success", status_code=303)


# ---------- ADMIN PAGE ----------
@app.get("/success", response_class=HTMLResponse)
def success_page(request: Request):
    return templates.TemplateResponse(
        "success.html",
        {"request": request}
    )
