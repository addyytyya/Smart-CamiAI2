from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# ENABLE STATIC FILES
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home():
    return "<h2>Home Page (connect this later)</h2>"

@app.get("/links", response_class=HTMLResponse)
def links(request: Request):
    links_data = {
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

    return templates.TemplateResponse(
        "links.html",
        {"request": request, "links": links_data}
    )
