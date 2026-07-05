# 🤖 AI Recruitment System Chatbot

An AI-powered Recruitment System Chatbot that assists recruiters in screening resumes, matching candidates with job descriptions, rewriting job descriptions, and generating interview questions using Large Language Models (LLMs).

---

## 📌 Project Overview

Recruiters often receive hundreds of resumes for a single job opening, making manual screening time-consuming and inefficient.

This project automates the recruitment process by combining semantic search, vector databases, and Generative AI to identify the most suitable candidates based on a given job description.

The chatbot is built using **LangGraph**, **Google Gemini**, **ChromaDB**, and **Hugging Face Embeddings**.

---

## ✨ Features

- 📄 Load and parse Job Descriptions
- 👥 Count the number of applicants
- 🔍 Semantic Resume Search using ChromaDB
- 🎯 Candidate Skill Matching
- 🤖 AI-powered Candidate Evaluation using Gemini
- 📝 Rewrite Job Descriptions professionally
- 💬 Generate Technical Interview Questions
- 🧠 LangGraph workflow-based chatbot
- ⚡ Fast semantic search using vector embeddings

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| LangGraph | AI Workflow Orchestration |
| LangChain | LLM Integration |
| Google Gemini API | Candidate Evaluation & Text Generation |
| ChromaDB | Vector Database |
| Hugging Face Embeddings | Resume Embeddings |
| VS Code | Development Environment |

---

## 📂 Project Structure

```
Recruitment-System-Chatbot/
│
├── app.py
├── graph.py
├── nodes.py
├── state.py
├── parser.py
├── prompts.py
├── tools.py
├── vectorstore.py
├── config.py
├── build_vectorstore.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── chroma_db/
│
├── jd/
│   └── python_backend_developer.txt
│
└── resumes/
    ├── resume1.txt
    ├── resume2.txt
    ├── ...
    └── resume10.txt
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/manojna256/Recruitment-system-Chatbot.git
```

Move into the project folder

```bash
cd Recruitment-System-Chatbot
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Build the vector database

```bash
python build_vectorstore.py
```

Run the chatbot

```bash
python app.py
```

---

## 💬 Example Queries

You can ask the chatbot:

- How many applicants are there?
- Find Python Backend candidates
- Rewrite the job description
- Generate interview questions
- Find candidates with Docker experience
- Find AI Engineer resumes

---

## 🔄 Workflow

```
User
   │
   ▼
LangGraph Router
   │
   ├── Count Applicants
   ├── Resume Search
   ├── Rewrite Job Description
   ├── Interview Questions
   └── Salary Node
          │
          ▼
     ChromaDB Search
          │
          ▼
 Resume Embeddings
          │
          ▼
 Gemini AI Evaluation
          │
          ▼
 Final Response
```

---

## 📸 Sample Output

### Count Applicants

```
There are 10 applicants.
```

### Resume Search

```
Top Matching Candidates

Rahul Sharma
✔ Python
✔ FastAPI
✔ Docker

Recommendation:
Proceed to Technical Interview
```

### Rewrite Job Description

```
Professional ATS-friendly Job Description generated successfully.
```

### Interview Questions

```
1. Explain REST APIs.
2. What is FastAPI?
3. Difference between Flask and Django?
...
```

---

## 🚀 Future Enhancements

- Web Interface using Streamlit or Flask
- PDF Resume Upload
- Resume Ranking Dashboard
- ATS Score Generation
- Email Notifications
- Candidate Shortlisting
- Interview Scheduling
- LinkedIn Integration
- Multi-language Support

---

## 🎯 Learning Outcomes

Through this project, I learned:

- LangGraph workflow orchestration
- Retrieval-Augmented Generation (RAG)
- Vector databases using ChromaDB
- Semantic search using embeddings
- Google Gemini API integration
- AI-powered resume screening
- Prompt Engineering
- LangChain development

---
## 🎥 Demo Video

Watch the project demonstration here:

## 🎥 Demo Video

Watch the project demonstration here:

[https://drive.google.com/your-video-link](https://drive.google.com/file/d/1-ij4SCKT7TXV_wtuO2OxHHLqYgRPQfw9/view?usp=sharing)

## 👨‍💻 Author

**Akula Manojna**

Computer Science Student

**Kamera Jyoshna**

Computer Science Student

**Gunti Anusha**

Computer Science Student

**K Indira Priyadarshini**

Computer Science Student




---

## 📄 License

This project is developed for educational and learning purposes.
