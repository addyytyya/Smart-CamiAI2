from fastapi import FastAPI
from timetable import get_all_empty_acr

app = FastAPI()

@app.get("/all-empty-classrooms")
def all_empty_classrooms():
    return get_all_empty_acr()
