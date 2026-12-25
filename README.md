# 🤖 Agentic RAG & Data Analysis Copilot

An intelligent AI-powered data analysis platform that combines **Agentic AI, RAG (Retrieval-Augmented Generation), SQL querying, and automated data analysis** to answer business and compliance-related questions using structured and unstructured data.

The system dynamically selects the appropriate AI agents to retrieve information, execute SQL queries, analyze datasets, perform external research, generate visualizations, and provide evidence-grounded answers.

---

## 🚀 Key Features

- **Multi-format File Upload:** Upload CSV, Excel, PDF, DOCX, and TXT files.
- **Intelligent File Routing:** Automatically routes uploaded files to the appropriate ingestion pipeline.
- **Structured Data Processing:** Stores CSV and Excel data in PostgreSQL using SQLAlchemy.
- **Document Processing:** Extracts, chunks, and generates embeddings from documents before storing them in ChromaDB.
- **Agentic AI Workflow:** Uses LangGraph to coordinate multiple specialized AI agents.
- **Natural Language to SQL:** Ask questions about uploaded datasets using natural language.
- **Retrieval-Augmented Generation:** Retrieves relevant information from uploaded documents.
- **Autonomous Data Analysis:** Performs calculations, aggregations, comparisons, and trend analysis.
- **External Research:** Uses Tavily search when external information is required.
- **Data Visualization:** Generates charts and visual representations of analysis results.
- **Answer Validation:** Validates generated answers against retrieved evidence.
- **Report Generation:** Generates downloadable PDF, Excel, and CSV reports.
- **Interactive Frontend:** Provides a Streamlit-based user interface.

---

## 🏗️ System Architecture

```text
                  STREAMLIT FRONTEND
                         |
                         |
                    FASTAPI BACKEND
                         |
             +-----------+-----------+
             |                       |
        FILE UPLOAD                CHAT API
             |                       |
        FILE ROUTER             LANGGRAPH GRAPH
             |                       |
       +-----+------+          SUPERVISOR AGENT
       |            |                 |
    CSV/EXCEL    PDF/DOCX/TXT         |
       |            |          +------+------+------+
       |            |          |      |      |      |
       v            v          SQL    RAG  RESEARCH ANALYSIS
   PREPROCESS    EXTRACTION   AGENT  AGENT  AGENT   AGENT
       |            |          |      |      |      |
       v            v          |      |      |      |
   SQLALCHEMY    CHUNKING      |      |      |      |
       |            |          |      |      |      |
       v            v          |      |      |      |
   POSTGRESQL   EMBEDDINGS <----+------+      |      |
                    |                         |      |
                    v                         |      |
                 CHROMADB                     |      |
                    |                         |      |
                    +-------------------------+------+
                                      |
                                      v
                              VALIDATION AGENT
                                      |
                                      v
                                FINAL ANSWER
                                      |
                                      v
                              REPORT GENERATION
```

### How the system works

1. The user uploads a file through the Streamlit frontend.
2. FastAPI receives the file and forwards it to the file router.
3. The file router identifies the file type.
4. CSV and Excel files are processed and stored in PostgreSQL.
5. PDF, DOCX, and TXT files are extracted, chunked, embedded, and stored in ChromaDB.
6. The user asks a question through the AI chat interface.
7. The LangGraph Supervisor Agent determines which specialist agents are required.
8. The selected agents retrieve information, execute queries, or perform research.
9. The Analysis Agent combines available results and generates insights.
10. The Validation Agent checks the final answer against available evidence.
11. The frontend displays the answer, relevant results, and visualizations.
12. Users can generate and download reports.

---

## 🧠 Multi-Agent Architecture

The project uses LangGraph to orchestrate specialized AI agents.

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Determines which agents should execute a task. |
| SQL Agent | Generates and executes read-only SQL queries against PostgreSQL. |
| RAG Agent | Retrieves relevant document chunks from ChromaDB. |
| Research Agent | Retrieves external information using Tavily. |
| Analysis Agent | Performs data analysis, calculations, and interpretation. |
| Validation Agent | Checks the final response against available evidence. |

### Agent Execution Workflow

```text
User Question
     |
     v
Supervisor Agent
     |
     v
Select Required Agents
     |
     +----------+----------+----------+
     |          |          |          |
     v          v          v          v
    SQL        RAG      Research   Analysis
   Agent      Agent      Agent      Agent
     |          |          |          |
     +----------+----------+----------+
                       |
                       v
                 Analysis Agent
                       |
                       v
                Validation Agent
                       |
                       v
                  Final Answer
```

The workflow executes selected agents in a controlled sequence. Analysis uses the outputs of the relevant specialist agents.

---

## 🛠️ Technology Stack

### Backend
- Python
- FastAPI
- LangGraph
- LangChain
- SQLAlchemy
- PostgreSQL

### AI and LLM
- OpenAI API
- LangChain OpenAI
- LangGraph

### Vector Database and RAG
- ChromaDB
- Sentence Transformers
- Embeddings
- Document Chunking

### Data Processing
- Pandas
- NumPy
- OpenPyXL
- PyPDF

### External Research
- Tavily Search API

### Frontend
- Streamlit
- Plotly
- Requests

---

## 📂 Project Structure

```text
Agentic_RAG_Copilot/
│
├── backend/
│   │
│   ├── main.py
│   ├── .env
│   ├── requirements.txt
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── routes/
│   │   ├── upload.py
│   │   ├── chat.py
│   │   └── reports.py
│   │
│   ├── ingestion/
│   │   ├── file_router.py
│   │   ├── structured_ingestion.py
│   │   ├── document_ingestion.py
│   │   ├── csv_loader.py
│   │   ├── excel_loader.py
│   │   ├── pdf_extractor.py
│   │   ├── doc_extractor.py
│   │   ├── preprocessing.py
│   │   ├── chunking.py
│   │   └── embeddings.py
│   │
│   ├── databases/
│   │   ├── postgres.py
│   │   ├── models.py
│   │   ├── table_manager.py
│   │   ├── schema_inspector.py
│   │   ├── chroma.py
│   │   └── metadata_store.py
│   │
│   ├── tools/
│   │   ├── sql_tools.py
│   │   ├── retrieval_tools.py
│   │   ├── analysis_tools.py
│   │   ├── visualization_tools.py
│   │   └── web_search_tools.py
│   │
│   ├── agents/
│   │   ├── supervisor.py
│   │   ├── sql_agent.py
│   │   ├── rag_agent.py
│   │   ├── analysis_agent.py
│   │   ├── research_agent.py
│   │   └── validation_agent.py
│   │
│   ├── graph/
│   │   ├── __init__.py
│   │   ├── state.py
│   │   ├── nodes.py
│   │   ├── edges.py
│   │   ├── prompts.py
│   │   └── workflow.py
│   │
│   ├── services/
│   │   ├── report_service.py
│   │   ├── chart_service.py
│   │   ├── session_service.py
│   │   └── dataset_service.py
│   │
│   └── schemas/
│       ├── upload_schema.py
│       ├── query_schema.py
│       └── response_schema.py
│
└── Frontend/
    ├── app.py
    └── requirements.txt
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Agentic_RAG_Copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install backend dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the backend directory.

```env
OPENAI_API_KEY=your_openai_api_key

TAVILY_API_KEY=your_tavily_api_key

DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/rag_copilot

CHROMA_PERSIST_DIRECTORY=./chroma_db
```

Replace the example database credentials and API keys with your own values.

Make sure PostgreSQL is installed, running, and the database has been created.

### 5. Start the backend

From the project root, run:

```bash
uvicorn src.rag_data_agent.main:app --reload --port 8000
```

Adjust the import path if your `main.py` is located differently.

Backend API:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Install frontend dependencies

Open another terminal:

```bash
cd Frontend
pip install streamlit requests pandas plotly python-dotenv
```

### 7. Start the Streamlit frontend

```bash
streamlit run app.py
```

Frontend URL:

```text
http://localhost:8501
```

The frontend should connect to the backend at:

```text
http://127.0.0.1:8000
```

If needed, configure the `BACKEND_URL` environment variable before starting Streamlit.

---

## 📡 API Endpoints

The frontend communicates with the FastAPI backend through REST APIs.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload/` | Upload and process files |
| POST | `/api/chat` | Submit questions to the AI agent workflow |
| POST | `/reports/generate` | Generate reports |
| GET | `/reports/download/{filename}` | Download generated reports |

Actual endpoint paths should match the route prefixes configured in FastAPI.

---

## 📊 Supported File Types

| File Type | Processing Pipeline | Storage |
|---|---|---|
| CSV | CSV Loader → Preprocessing → Dynamic Table | PostgreSQL |
| XLSX | Excel Loader → Preprocessing → Dynamic Table | PostgreSQL |
| XLS | Excel Loader → Preprocessing → Dynamic Table | PostgreSQL |
| PDF | PDF Extraction → Chunking → Embeddings | ChromaDB |
| DOCX | Document Extraction → Chunking → Embeddings | ChromaDB |
| TXT | Text Extraction → Chunking → Embeddings | ChromaDB |

### Why two databases?

**PostgreSQL**

Used for structured data such as sales records, financial data, customer information, and tabular datasets.

**ChromaDB**

Used for unstructured documents such as reports, policies, contracts, and PDF documents.

The system selects the appropriate retrieval approach depending on the user's question.

---

## 💬 Example Use Cases

### 1. Structured Data Analysis

Upload `sales.csv` and ask:

- What is the total revenue?
- Which region has the highest sales?
- Show monthly revenue trends.
- Compare sales performance across different products.

The Supervisor can route these questions to the SQL Agent and Analysis Agent.

### 2. Document-Based Question Answering

Upload a PDF report and ask:

- Summarize the main findings.
- What are the key recommendations?
- Find the compliance requirements mentioned in the document.
- What does the document say about risk management?

The RAG Agent retrieves relevant document chunks and generates an evidence-grounded response.

### 3. Combined SQL and RAG Analysis

Upload a sales dataset and a business strategy PDF.

Ask:

- Compare actual sales performance with the business targets mentioned in the report.
- Identify regions that are underperforming and explain possible reasons using the uploaded documents.

The system can combine SQL retrieval, document retrieval, and analysis to answer the question.

### 4. External Research

Ask:

- Research recent market developments related to this industry.
- Compare the uploaded business report with recent external information.

The Research Agent can use Tavily when external information is needed.

---

## 📈 Report Generation

The application supports report generation in:

- PDF
- Excel (XLSX)
- CSV

Reports can include analysis results, charts, and source references depending on the report configuration.

---

## 🔐 Security Considerations

For production deployment, implement the following:

- Keep API keys and database credentials in environment variables.
- Never commit `.env` files to GitHub.
- Validate uploaded file extensions, MIME types, content, and file sizes.
- Use generated safe table names for dynamic SQL tables.
- Restrict SQL Agent execution to read-only queries.
- Use a PostgreSQL database role with SELECT-only permissions for agent queries.
- Enforce dataset and document ownership checks.
- Restrict access to uploaded and generated files.
- Add authentication and authorization to the APIs.
- Apply request limits and SQL execution timeouts.

---

## 🔮 Future Improvements

- Persistent user authentication and session management.
- PostgreSQL-backed LangGraph checkpointing.
- Parallel agent execution for independent tasks.
- More advanced SQL query validation.
- Improved semantic and hybrid search.
- Streaming AI responses.
- Background ingestion for large files.
- Scheduled report generation.
- Advanced interactive visualizations.
- Agent evaluation and observability.
- Docker-based deployment.
- Cloud deployment and scalable storage.

---

## 🎯 Project Objective

The goal of this project is to build an intelligent autonomous data analysis system that can understand user questions, dynamically select the required tools and agents, retrieve relevant information from structured and unstructured sources, perform analysis, and generate reliable answers.

Instead of relying on a single LLM response, the platform uses a multi-agent workflow to divide complex tasks into specialized operations and combine their results.

---

## 👨‍💻 Author

**Your Name**

GitHub: <YOUR_GITHUB_PROFILE_URL>

LinkedIn: <YOUR_LINKEDIN_PROFILE_URL>

---

⭐ If you find this project interesting, consider giving the repository a star!
