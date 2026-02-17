from fastapi import FastAPI, UploadFile, File, Form, HTTPException, status, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import uuid4
import shutil
import os
from datetime import date
app = FastAPI()

# Create uploads folder if not exists
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# In-memory storage
candidates = []

class CandidateResponse(BaseModel):
    id: str
    full_name: str
    
    dob: date = Form(...)

    contact_number: str
    contact_address: str
    education_qualification: str
    graduation_year: int
    years_of_experience: int
    skill_set: List[str]
    resume_filename: str

@app.get("/health", status_code=status.HTTP_200_OK)
def health():
    return {"status": "healthy"}

@app.post("/candidates", response_model=CandidateResponse, status_code=status.HTTP_201_CREATED)
async def upload_candidate(
    full_name: str = Form(...),
    dob: str = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: int = Form(...),
    skill_set: str = Form(...),  # comma separated
    resume: UploadFile = File(...)
):
    # Validate file type
    allowed_types = ["application/pdf",
                     "application/msword",
                     "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]

    if resume.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Invalid file type")

    candidate_id = str(uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{candidate_id}_{resume.filename}")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    skill_list = [skill.strip() for skill in skill_set.split(",")]

    candidate_data = {
        "id": candidate_id,
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "contact_address": contact_address,
        "education_qualification": education_qualification,
        "graduation_year": graduation_year,
        "years_of_experience": years_of_experience,
        "skill_set": skill_list,
        "resume_filename": resume.filename
    }

    candidates.append(candidate_data)

    return candidate_data

@app.get("/candidates", response_model=List[CandidateResponse])
def list_candidates(
    skill: Optional[str] = Query(None),
    experience: Optional[int] = Query(None),
    graduation_year: Optional[int] = Query(None)
):
    results = candidates

    if skill:
        results = [c for c in results if skill.lower() in [s.lower() for s in c["skill_set"]]]

    if experience is not None:
        results = [c for c in results if c["years_of_experience"] >= experience]

    if graduation_year is not None:
        results = [c for c in results if c["graduation_year"] == graduation_year]

    return results

@app.get("/candidates/{candidate_id}", response_model=CandidateResponse)
def get_candidate(candidate_id: str):
    for c in candidates:
        if c["id"] == candidate_id:
            return c
    raise HTTPException(status_code=404, detail="Candidate not found")

@app.delete("/candidates/{candidate_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_candidate(candidate_id: str):
    for c in candidates:
        if c["id"] == candidate_id:
            candidates.remove(c)
            return
    raise HTTPException(status_code=404, detail="Candidate not found")
