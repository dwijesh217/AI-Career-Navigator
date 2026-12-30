# 🚀 AI Career Navigator

An AI-powered career assistance platform that helps job seekers analyze resumes, evaluate job compatibility, receive personalized career recommendations, and ask questions about their resumes using Retrieval-Augmented Generation (RAG).

## ✨ Features

### 1. Resume Analysis
- Upload and extract text from PDF resumes.
- Analyze candidate skills and experience.
- Retrieve relevant resume information.

### 2. Job Description Matching
- Compare resumes against job descriptions.
- Calculate compatibility scores based on required skill coverage.
- Identify relevant skills and missing requirements.

### 3. AI Career Recommendations
- Generate personalized career recommendations using Google Gemini.
- Provide suggestions based on resume information and job requirements.

### 4. AI Career Assistant
- Ask questions about your resume.
- Get context-aware responses using RAG.
- Retrieve relevant resume information using TF-IDF and cosine similarity.
- Maintain conversational chat history.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Model | Google Gemini API |
| RAG | TF-IDF, Cosine Similarity |
| Machine Learning | Scikit-learn |
| API Communication | REST API |
| Resume Processing | PDF Text Extraction |

## 🏗️ Project Architecture

```text
AI-Career-Navigator/
│
├── backend/
│   ├── ai_recommender.py
│   ├── intent_classifier.py
│   ├── main.py
│   ├── matching_engine.py
│   ├── rag_engine.py
│   └── resume_processor.py
│
├── frontend/
│   ├── app.py
│   └── style.css
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dwijesh217/AI-Career-Navigator.git
```

### 2. Navigate to the project directory

```bash
cd AI-Career-Navigator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install project dependencies

Install the dependencies listed in the project's `requirements.txt` file.

### 6. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never publish your API key or `.env` file.

### 7. Start the FastAPI backend

```bash
python -m uvicorn backend.main:app --reload
```

### 8. Start the Streamlit frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

### 9. Access the application

Frontend: http://localhost:8501

FastAPI documentation: http://127.0.0.1:8000/docs

## 🔐 Security

- API keys are stored in environment variables.
- Sensitive configuration files are excluded using `.gitignore`.
- Uploaded resume files are excluded from Git tracking.

## 👨‍💻 Developer

**Dwijesh Tatipigari**

GitHub: [@dwijesh217](https://github.com/dwijesh217)

## 📌 Project Repository

[AI Career Navigator](https://github.com/dwijesh217/AI-Career-Navigator)