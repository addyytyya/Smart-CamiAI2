from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse, Response
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
from datetime import datetime
from google import genai
import uvicorn

# ==================== APP INIT ====================
app = FastAPI(title="Smart Campus AI")

# ==================== CORS ====================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "AIzaSyBKn43Y1seTDLFPbe9h_s0orMN8uYQhzEo" 
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "models/gemini-2.5-flash"  

# ==================== TEMPLATES ====================
complaint_templates = Jinja2Templates(directory="Complaint Box/templates")
links_templates = Jinja2Templates(directory="Links page/templates")

# ==================== DATABASE ====================
def get_db():
    conn = sqlite3.connect("Complaint Box/complaints.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            complaint TEXT,
            status TEXT DEFAULT 'Pending',
            date TEXT,
            checked_date TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ==================== CHATBOT ====================
@app.get("/api/models")
def list_models():
    """
    List available models for your API key.
    Use this to pick the correct model for generate_content.
    """
    try:
        models = client.models.list()
        supported = []
        for m in models:
            supported.append({
                "name": m.name,
                "supported_actions": m.supported_actions
            })
        return supported
    except Exception as e:
        return {"error": str(e)}

@app.post("/api/chat")
async def chat_with_bot(request: Request):
    """
    Chat endpoint using Gemini.
    """
    try:
        data = await request.json()
        user_message = data.get("message", "").strip()
        if not user_message:
            return JSONResponse({"response": "Please type a message."})

        system_prompt = "You are Smart Campus Assistant. Reply clearly, concisely, and friendly."

        # Generate response using Gemini
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=f"{system_prompt}\n\nUser: {user_message}"
        )

        return JSONResponse({"response": response.text})

    except genai.errors.ClientError as e:
        if e.code == 429:
            return JSONResponse({"response": "API quota exceeded. Try again later."}, status_code=429)
        return JSONResponse({"response": f"Gemini Error: {str(e)}"}, status_code=500)
    except Exception as e:
        return JSONResponse({"response": f"Error: {str(e)}"}, status_code=500)

# ==================== MAIN PAGE ====================
@app.get("/", response_class=HTMLResponse)
async def home():
    with open("Main Page/index.html", encoding="utf-8") as f:
        return f.read()

# ==================== CLASSROOM MODULE ====================
EMPTY_CLASSES = {
    "Monday": {
        "11:00-12:00": ["ACR-1", "ACR-5"],
        "12:00-01:00": ["ACR-1", "ACR-3", "ACR-5"],
        "1:30-2:30": [""],
        "2:30-3:30": [""],
        "3:30-4:30": ["ACR-3", "ACR-4"],
        "4:30-5:30": ["ACR-1", "ACR-3", "ACR-4"]
    },
    "Tuesday": {
        "11:00-12:00": [""],
        "12:00-01:00": [""],
        "1:30-2:30": ["ACR-5"],
        "2:30-3:30": ["ACR-5"],
        "3:30-4:30": ["ACR-3", "ACR-4", "ACR-5"],
        "4:30-5:30": ["ACR-3", "ACR-4", "ACR-5"]
    },
    "Wednesday": {
        "11:00-12:00": ["ACR-5"],
        "12:00-01:00": ["ACR-5"],
        "1:30-2:30": [""],
        "2:30-3:30": [""],
        "3:30-4:30": ["ACR-1", "ACR-3", "ACR-4"],
        "4:30-5:30": ["ACR-1", "ACR-2", "ACR-3", "ACR-4"]
    },
    "Thursday": {
        "11:00-12:00": [""],
        "12:00-01:00": [""],
        "1:30-2:30": [""],
        "2:30-3:30": ["ACR-4"],
        "3:30-4:30": ["ACR-1", "ACR-2"],
        "4:30-5:30": ["ACR-1", "ACR-2", "ACR-5"]
    },
    "Friday": {
        "11:00-12:00": ["ACR-4"],
        "12:00-01:00": ["ACR-4"],
        "1:30-2:30": ["ACR-5"],
        "2:30-3:30": ["ACR-5"],
        "3:30-4:30": ["ACR-4", "ACR-5"],
        "4:30-5:30": ["ACR-4", "ACR-5"]
    }
}

@app.get("/classroom", response_class=HTMLResponse)
async def classroom_page():
    with open("Classroom available/index.html", encoding="utf-8") as f:
        return f.read()

@app.get("/classroom/style.css")
async def classroom_css():
    with open("Classroom available/style.css", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="text/css")

@app.get("/classroom/script.js")
async def classroom_js():
    with open("Classroom available/script.js", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="application/javascript")

@app.get("/empty-classes")
def empty_classes(day: str, time: str):
    return {
        "day": day,
        "time": time,
        "empty_classes": EMPTY_CLASSES.get(day, {}).get(time, [])
    }

# ==================== COMPLAINT BOX ====================
@app.get("/complaint", response_class=HTMLResponse)
def complaint_page(request: Request):
    return complaint_templates.TemplateResponse("index.html", {"request": request})

@app.post("/complaint")
def submit_complaint(
    name: str = Form(...),
    email: str = Form(...),
    complaint: str = Form(...)
):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO complaints (name, email, complaint, date) VALUES (?, ?, ?, ?)",
        (name, email, complaint, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    conn.close()
    return RedirectResponse("/complaint/success", status_code=303)

@app.get("/complaint/success", response_class=HTMLResponse)
def complaint_success(request: Request):
    return complaint_templates.TemplateResponse("success.html", {"request": request})

@app.get("/complaint/track", response_class=HTMLResponse)
def track_page(request: Request):
    return complaint_templates.TemplateResponse("track.html", {"request": request, "result": None})

@app.post("/complaint/track", response_class=HTMLResponse)
def track_complaint(request: Request, email: str = Form(...)):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM complaints WHERE email = ?", (email,))
    result = cursor.fetchall()
    conn.close()
    return complaint_templates.TemplateResponse("track.html", {"request": request, "result": result})

@app.get("/complaint/status/{complaint_id}", response_class=HTMLResponse)
def view_complaint_status(request: Request, complaint_id: int):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM complaints WHERE id = ?", (complaint_id,))
    complaint = cursor.fetchone()
    conn.close()
    if complaint:
        return complaint_templates.TemplateResponse("status.html", {"request": request, "complaint": complaint})
    return HTMLResponse("<h2>Complaint not found</h2>", status_code=404)

@app.get("/complaint/admin", response_class=HTMLResponse)
def admin_panel(request: Request):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM complaints ORDER BY id DESC")
    complaints = cursor.fetchall()
    conn.close()
    return complaint_templates.TemplateResponse("admin.html", {"request": request, "complaints": complaints})

@app.get("/complaint/mark_checked/{cid}")
def mark_checked(cid: int):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE complaints SET status='Checked', checked_date=? WHERE id=?",
        (datetime.now().strftime("%Y-%m-%d %H:%M"), cid)
    )
    conn.commit()
    conn.close()
    return RedirectResponse("/complaint/admin", status_code=303)

@app.get("/complaint/delete/{cid}")
def delete_complaint(cid: int):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM complaints WHERE id=?", (cid,))
    conn.commit()
    conn.close()
    return RedirectResponse("/complaint/admin", status_code=303)

# ==================== LINKS PAGE ====================
@app.get("/links", response_class=HTMLResponse)
def links_page(request: Request):
    links = {
        "Scholarships": [
            {"name": "National Scholarship Portal", "url": "https://scholarships.gov.in"},
            {"name": "AICTE Scholarships", "url": "https://www.aicte-india.org"}
        ],
        "Coding": [
            {"name": "Apna College", "url": "https://www.youtube.com/@ApnaCollegeOfficial"},
            {"name": "freeCodeCamp", "url": "https://www.freecodecamp.org"},
            {"name": "GeeksforGeeks", "url": "https://www.geeksforgeeks.org"}
        ],
        "Soft Skills": [
            {"name": "SkillsYouNeed", "url": "https://www.skillsyouneed.com"},
            {"name": "Coursera Communication", "url": "https://www.coursera.org"}
        ],
        "English": [
            {"name": "BBC Learning English", "url": "https://www.bbc.co.uk/learningenglish"},
            {"name": "Grammarly Blog", "url": "https://www.grammarly.com/blog"}
        ],
        "Events": [
            {"name": "Techsprint", "url": "https://vision.hack2skill.com/"},
            {"name": "Techsprint Registration", "url": "https://tinyurl.com/gdg-hackathon"}
        ]
    }
    return links_templates.TemplateResponse("links.html", {"request": request, "links": links})

@app.get("/links/style.css")
async def links_css():
    with open("Links page/static/style.css", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="text/css")

# ==================== NOTES ====================
@app.get("/notes", response_class=HTMLResponse)
async def notes():
    with open("Notes/index.html", encoding="utf-8") as f:
        return f.read()

@app.get("/notes/style.css")
async def notes_css():
    with open("Notes/style.css", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="text/css")

@app.get("/notes/script.js")
async def notes_js():
    with open("Notes/script.js", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="application/javascript")

# ==================== RUN APP ====================
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)