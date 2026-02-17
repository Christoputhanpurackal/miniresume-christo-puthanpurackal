# Mini Resume Collector - Christo Puthanpurackal

## Overview

Mini Resume Collector is a REST API built using **FastAPI** that allows:

- Uploading candidate resumes (PDF/DOC/DOCX)
- Capturing and storing candidate metadata
- Filtering candidates by skill, experience, and graduation year
- Retrieving candidate details by ID
- Deleting candidate records

All candidate data is stored **in memory** (no database is used).  
Uploaded resume files are saved locally in the `uploads/` directory.

---

## Technology Stack

- Python 3.11
- FastAPI
- Uvicorn
- Pydantic
- python-multipart

---

## Python Version

Python 3.11

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/christoputhanpurackal/miniresume-christo-puthanpurackal.git
```

### 2. Navigate to Project Folder

```bash
cd miniresume-christo-puthanpurackal
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

The application will run at:

```
http://127.0.0.1:8000
```

Swagger API documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

---

### 1️⃣ Health Check

**GET** `/health`

Response:

```json
{
  "status": "healthy"
}
```

Status Code: **200 OK**

---

### 2️⃣ Upload Candidate

**POST** `/candidates`

Content-Type: `multipart/form-data`

#### Required Fields:

- `full_name` (string)
- `dob` (date in YYYY-MM-DD format)
- `contact_number` (string)
- `contact_address` (string)
- `education_qualification` (string)
- `graduation_year` (integer)
- `years_of_experience` (integer)
- `skill_set` (comma-separated string)
- `resume` (PDF/DOC/DOCX file)

#### Example Response:

```json
{
  "id": "24ac5c86-c177-4526-af54-ce427de55fad",
  "full_name": "Christo Puthanpurackal",
  "dob": "2002-07-18",
  "contact_number": "7902661908",
  "contact_address": "Chennai",
  "education_qualification": "BTech Computer Science",
  "graduation_year": 2024,
  "years_of_experience": 0,
  "skill_set": ["Python", "FastAPI"],
  "resume_filename": "resume.pdf"
}
```

Status Code: **201 Created**

---

### 3️⃣ List Candidates

**GET** `/candidates`

#### Optional Query Parameters:

- `skill` → Filter by skill (case-insensitive)
- `experience` → Minimum years of experience
- `graduation_year` → Exact graduation year

#### Example Requests:

```
GET /candidates?skill=Python
GET /candidates?experience=2
GET /candidates?graduation_year=2024
GET /candidates?skill=Python&experience=1
```

Status Code: **200 OK**

---

### 4️⃣ Get Candidate by ID

**GET** `/candidates/{candidate_id}`

Example:

```
GET /candidates/24ac5c86-c177-4526-af54-ce427de55fad
```

Status Codes:
- **200 OK** (if found)
- **404 Not Found** (if not found)

---

### 5️⃣ Delete Candidate

**DELETE** `/candidates/{candidate_id}`

Status Codes:
- **204 No Content** (if deleted successfully)
- **404 Not Found** (if candidate does not exist)

---

## Project Structure

```
miniresume-christo-puthanpurackal/
│
├── main.py
├── requirements.txt
├── README.md
└── uploads/
```

---

## Important Notes

- Data is stored in memory and will reset when the server restarts.
- Uploaded files are saved locally inside the `uploads/` directory.
- Only PDF, DOC, and DOCX file types are accepted.
- The FastAPI instance is named `app` as required.
- Proper REST status codes are implemented throughout the API.

---

## Submission Checklist

- Repository is public.
- Repository name follows required format.
- Contains:
  - `main.py`
  - `requirements.txt`
  - `README.md`
- `venv/` is not uploaded.
- Collaborator `hr-tl` has been added.
- Project runs without modification.
