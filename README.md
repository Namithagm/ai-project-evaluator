# ⚡ AI Project Evaluator

> Instant AI-powered project feedback — powered by **Groq + LLaMA 3**, built with **FastAPI + Streamlit**.

---

## 🗂 Project Structure

```
ai_project_evaluator/
├── backend/
│   ├── main.py              # FastAPI app
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app.py               # Streamlit UI
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 🔑 Prerequisites

- Python 3.10+
- A **Groq API key** → [console.groq.com](https://console.groq.com)

---

## 🚀 Quick Start (Local)

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
export GROQ_API_KEY=your_key_here
uvicorn main:app --reload --port 8000
```

Test it:
```bash
curl -X POST http://localhost:8000/evaluate \
  -H "Content-Type: application/json" \
  -d '{"project": "I built a CLI tool in Python that parses CSV files and outputs summary statistics."}'
```

### 2. Frontend

```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

Open → **http://localhost:8501**

---

## 🐳 Docker (One Command)

```bash
# In the root folder
GROQ_API_KEY=your_key_here docker-compose up --build
```

- Frontend → http://localhost:8501  
- Backend API → http://localhost:8000  
- Docs → http://localhost:8000/docs

---

## 📦 API Reference

### `POST /evaluate`

**Request:**
```json
{ "project": "Your project description here" }
```

**Response:**
```json
{
  "score": 82,
  "strengths": ["Clean architecture", "Real-time sync"],
  "weaknesses": ["No tests", "Missing error handling"],
  "complexity": "Intermediate",
  "interview_ready": true,
  "improvements": ["Add unit tests", "Add rate limiting", "Write API docs"]
}
```

---

## 🎨 UI Features

- Dark glassmorphism theme
- Score ring with progress bar
- Color-coded strength/weakness/improvement cards
- Complexity & interview-readiness badges
- Raw JSON inspector
- Responsive two-column layout

---

## 🧠 Model

Uses **LLaMA 3 70B** via Groq's ultra-fast inference API.  
Switch model in `backend/main.py` → `model="llama3-70b-8192"`
