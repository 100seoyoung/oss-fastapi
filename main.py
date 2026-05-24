from fastapi import FastAPI
from model import Course
import json
import os

app = FastAPI()

FILE_PATH = "courses.json"


def load_courses():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_courses(courses):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)


@app.get("/courses")
def get_courses():
    courses = load_courses()
    return courses


@app.post("/courses")
def add_course(course: Course):
    courses = load_courses()
    courses.append(course.dict())
    save_courses(courses)

    return {
        "message": "수강기록이 추가되었습니다.",
        "added_course": course
    }