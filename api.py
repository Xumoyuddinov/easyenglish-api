
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import get_words
from database import create_database, add_words, get_words
app = FastAPI(title="EasyEnglish API")
@app.on_event("startup")
def startup():
    create_database()
    add_words()

# Temporary development setting.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://xumoyuddinov.github.io",
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to EasyEnglish API!"}


@app.get("/api/vocabulary")
def vocabulary(level: str = None):

    words = get_words()

    result = []

    for index, word in enumerate(words, start=1):

        if level and word[3].upper() != level.upper():
            continue

        result.append({
            "id": index,
            "word": word[0],
            "translation": word[1],
            "example": word[2],
            "level": word[3]
        })

    return result

