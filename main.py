from fastapi import FastAPI, HTTPException
from typing import List, Optional
from models import Student
from database import students
from nlp_utils import analyze_sentiment, smart_search

app = FastAPI(
    title= " AI -Powered Student RESTful API",
    version= "1.0.0",
)

#smart search
@app.post("/search") #API endpoint for searching students based on name or course
def search_students(query: str): #query input string
    results = smart_search(students, query) # students is imported from database.py

    if not results:
        raise HTTPException(status_code=404, detail= "No matching students found")
    return {"count": len(results), "students":results}


