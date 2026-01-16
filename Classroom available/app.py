from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ YOU MAINTAIN THIS DATA
EMPTY_CLASSES = {
    "Monday": {
        "11:00-12:00": ["ACR-1", "ACR-5"],
        "12:00-01:00": ["ACR-1, ACR-3, ACR-5"],
        "1:30-2:30": [""],
        "2:30-3:30": [""],
        "3:30-4:30": ["ACR-3, ACR-4"],
        "4:30-5:30": ["ACR-1, ACR-3, ACR-4"]
    },
    "Tuesday": {
        "11:00-12:00": [""],
        "12:00-01:00": [""],
        "1:30-2:30": ["ACR-5"],
        "2:30-3:30": ["ACR-5"],
        "3:30-4:30": ["ACR-3, ACR-4, ACR-5"],
        "4:30-5:30": ["ACR-3, ACR-4, ACR-5"]
    },
   "Wednesday": {
        "11:00-12:00": ["ACR-5"],
        "12:00-01:00": ["ACR-5"],
        "1:30-2:30": [""],
        "2:30-3:30": [""],
        "3:30-4:30": ["ACR-1, ACR-3, ACR-4"],
        "4:30-5:30": ["ACR-1, ACR-2, ACR-3, ACR-4"]
    },
   "Thursday": {
        "11:00-12:00": [""],
        "12:00-01:00": [""],
        "1:30-2:30": [""],
        "2:30-3:30": ["ACR-4"],
        "3:30-4:30": ["ACR-1, ACR-2"],
        "4:30-5:30": ["ACR-1, ACR-2, ACR-5"]
    },
   "Friday": {
        "11:00-12:00": ["ACR-4"],
        "12:00-01:00": ["ACR-4"],
        "1:30-2:30": ["ACR-5"],
        "2:30-3:30": ["ACR-5"],
        "3:30-4:30": ["ACR-4, ACR-5"],
        "4:30-5:30": ["ACR-4, ACR-5"]
    },
}

@app.get("/empty-classes")
def get_empty_classes(day: str, time: str):
    classes = EMPTY_CLASSES.get(day, {}).get(time, [])
    return {
        "day": day,
        "time": time,
        "empty_classes": classes
    }
