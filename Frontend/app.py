 
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import uuid
import os
from pathlib import Path


st.set_page_config(
    page_title="Agentic RAG & Data Analysis Copilot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)

UPLOAD_API = f"{BACKEND_URL}/upload/"
CHAT_API = f"{BACKEND_URL}/api/chat"
REPORT_API = f"{BACKEND_URL}/reports/generate"


st.markdown("""
<style>
    .main-title {
        font-size: 30px;
        font-weight: 700;
    }

    .subtitle {
        color: #9CA3AF;
        font-size: 15px;
    }

    .stMetric {
        background-color: rgba(128,128,128,0.08);
        padding: 15px;
        border-radius: 10px;
    }

    div[data-testid="stSidebar"] {
        background-color: rgba(128,128,128,0.04);
    }
</style>
""", unsafe_allow_html=True)


if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

if "dataset_ids" not in st.session_state:
    st.session_state.dataset_ids = []

if "document_ids" not in st.session_state:
    st.session_state.document_ids = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


def api_error_message(error):
    if isinstance(error, requests.HTTPError):
        try:
            return error.response.json().get(
                "detail", str(error)
            )
        except Exception:
            return str(error)
    return str(error)


def upload_file(uploaded_file):

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            uploaded_file.type or "application/octet-stream"
        )
    }

    response = requests.post(
        UPLOAD_API,
        files=files,
        timeout=300
    )

    response.raise_for_status()
    return response.json()


def ask_ai(question):

    payload = {
        "question": question,
        "session_id": st.session_state.session_id,
        "dataset_ids": st.session_state.dataset_ids or None,
        "document_ids": st.session_state.document_ids or None,
        "include_chart": True,
        "include_reasoning": False
    }

    response = requests.post(
        CHAT_API,
        json=payload,
        timeout=300
    )

    response.raise_for_status()
    return response.json()


def create_report(report_format, include_charts, include_sources):

    payload = {
        "session_id": st.session_state.session_id,
        "dataset_ids": st.session_state.dataset_ids,
        "report_format": report_format,
        "include_charts": include_charts,
        "include_sources": include_sources
    }

    response = requests.post(
        REPORT_API,
        json=payload,
        timeout=300
    )

    response.raise_for_status()
    return response.json()


def download_report(filename):

    response = requests.get(
        f"{BACKEND_URL}/reports/download/{filename}",
        timeout=300
    )

    response.raise_for_status()
    return response.content


def display_chart(chart):

    if not chart:
        return

    chart_type = chart.get("chart_type", "bar")
    labels = chart.get("labels", [])
    datasets = chart.get("datasets", [])
    x_key = chart.get("x_key", "Category")

    if not datasets:
        st.info("No chart data available.")
        return

    rows = []

    for dataset in datasets:
        values = dataset.get("data", [])

        for index, value in enumerate(values):
            if index < len(labels):
                rows.append({
                    x_key: labels[index],
                    "Series": dataset.get("label", "Value"),
                    "Value": value
                })

    if not rows:
        st.info("No chart data available.")
        return

    df = pd.DataFrame(rows)

    if chart_type == "line":
        fig = px.line(
            df,
            x=x_key,
            y="Value",
            color="Series",
            markers=True
        )

    elif chart_type == "pie":
        fig = px.pie(
            df,
            names=x_key,
            values="Value",
            color="Series"
        )

    else:
        fig = px.bar(
            df,
            x=x_key,
            y="Value",
            color="Series",
            barmode="group"
        )

    st.plotly_chart(fig, use_container_width=True)


def display_chat_result(result):

    answer = result.get("answer", "No answer returned.")

    st.markdown("### 🤖 AI Answer")
    st.markdown(answer)

    sql_query = result.get("sql_query")

    if sql_query:
        with st.expander("SQL Query"):
            st.code(sql_query, language="sql")

    sql_result = result.get("sql_result")

    if sql_result:
        with st.expander("SQL Results"):
            if isinstance(sql_result, list):
                st.dataframe(
                    pd.DataFrame(sql_result),
                    use_container_width=True
                )
            else:
                st.write(sql_result)

    documents = result.get("retrieved_documents", [])

    if documents:
        with st.expander("📚 Retrieved Documents"):
            for index, doc in enumerate(documents):
                st.markdown(
                    f"**Document {index + 1}: "
                    f"{doc.get('source', 'Unknown')}**"
                )
                st.write(doc.get("text", ""))

    analysis = result.get("analysis")

    if analysis:
        with st.expander("📊 Analysis Details"):
            st.write(analysis)

    chart = result.get("chart")

    if chart:
        with st.expander("📈 Visualization", expanded=True):
            display_chart(chart)

    validation = result.get("validation")

    if validation:
        with st.expander("✅ Validation"):
            st.write(validation)



st.sidebar.title("🤖 RAG Copilot")

st.sidebar.caption("Agentic AI Data Analysis Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "File Upload",
        "AI Chat",
        "Reports"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Session Information")

st.sidebar.caption("Session ID")
st.sidebar.code(st.session_state.session_id)

st.sidebar.markdown("### Storage")

st.sidebar.metric(
    "Uploaded Files",
    len(st.session_state.uploaded_files)
)

st.sidebar.metric(
    "Datasets",
    len(st.session_state.dataset_ids)
)

st.sidebar.metric(
    "Documents",
    len(st.session_state.document_ids)
)


if page == "Dashboard":

    st.markdown(
        '<p class="main-title">Dashboard</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Your Agentic RAG & Data Analysis Workspace</p>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Files",
        len(st.session_state.uploaded_files)
    )

    col2.metric(
        "Structured Datasets",
        len(st.session_state.dataset_ids)
    )

    col3.metric(
        "Documents",
        len(st.session_state.document_ids)
    )

    col4.metric(
        "Questions Asked",
        len([
            msg for msg in st.session_state.chat_history
            if msg["role"] == "user"
        ])
    )

    st.divider()

    st.subheader("🚀 System Architecture")

    col1, col2 = st.columns(2)

    with col1:
        st.info("""
        **Structured Data Pipeline**

        CSV / Excel → Preprocessing → SQLAlchemy
        → PostgreSQL → SQL Agent
        """)

    with col2:
        st.success("""
        **Document Pipeline**

        PDF / DOCX / TXT → Extraction → Chunking
        → Embeddings → ChromaDB → RAG Agent
        """)

    st.subheader("🧠 Available AI Agents")

    agents = [
        ("Supervisor Agent", "Routes questions to specialist agents."),
        ("SQL Agent", "Queries structured PostgreSQL data."),
        ("RAG Agent", "Retrieves information from ChromaDB."),
        ("Research Agent", "Searches external information."),
        ("Analysis Agent", "Performs calculations and generates charts."),
        ("Validation Agent", "Checks the final answer against evidence.")
    ]

    for name, description in agents:
        st.markdown(f"- **{name}:** {description}")

    st.divider()

    st.subheader("📁 Recent Uploaded Files")

    if st.session_state.uploaded_files:
        st.dataframe(
            pd.DataFrame(st.session_state.uploaded_files),
            use_container_width=True
        )
    else:
        st.info("No files uploaded yet. Go to File Upload.")


elif page == "File Upload":

    st.title("📁 Upload Your Files")

    st.write(
        "Upload structured or unstructured data "
        "for AI-powered analysis."
    )

    uploaded_files = st.file_uploader(
        "Choose files",
        type=["csv", "xlsx", "xls", "pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if st.button("🚀 Upload Files", type="primary"):

        if not uploaded_files:
            st.warning("Please select files first.")

        else:

            for file in uploaded_files:

                try:

                    with st.spinner(
                        f"Processing {file.name}..."
                    ):

                        result = upload_file(file)

                    file_id = result.get("file_id")

                    if not any(
                        item.get("file_id") == file_id
                        for item in st.session_state.uploaded_files
                    ):

                        st.session_state.uploaded_files.append({
                            "filename": result.get("filename"),
                            "file_id": file_id,
                            "file_type": result.get("file_type"),
                            "status": result.get("status")
                        })

                    if result.get("dataset_id"):
                        dataset_id = result["dataset_id"]

                        if dataset_id not in st.session_state.dataset_ids:
                            st.session_state.dataset_ids.append(dataset_id)

                    if result.get("document_id"):
                        document_id = result["document_id"]

                        if document_id not in st.session_state.document_ids:
                            st.session_state.document_ids.append(document_id)

                    st.success(f"{file.name} uploaded successfully!")

                    with st.expander("Upload Details"):
                        st.json(result)

                except Exception as e:
                    st.error(
                        f"Upload failed: {api_error_message(e)}"
                    )


elif page == "AI Chat":

    st.title("💬 AI Data Analysis Chat")

    st.caption(
        "Ask natural language questions about your uploaded files."
    )

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("result"):
                display_chat_result(message["result"])

    question = st.chat_input(
        "Ask your data anything..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Supervisor is coordinating AI agents..."
                ):

                    result = ask_ai(question)

                display_chat_result(result)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": result.get(
                        "answer", "No answer returned."
                    ),
                    "result": result
                })

                st.session_state.last_result = result

            except Exception as e:

                error = api_error_message(e)

                st.error(f"Chat failed: {error}")

    if st.button("Clear Chat History"):

        st.session_state.chat_history = []
        st.session_state.last_result = None
        st.rerun()


elif page == "Reports":

    st.title("📄 Generate Reports")

    st.write(
        "Create reports from your uploaded datasets "
        "and AI-generated analysis."
    )

    if not st.session_state.uploaded_files:
        st.warning("Upload files before generating a report.")

    report_format = st.selectbox(
        "Report Format",
        ["pdf", "xlsx", "csv"]
    )

    include_charts = st.checkbox(
        "Include Charts",
        value=True
    )

    include_sources = st.checkbox(
        "Include Sources",
        value=True
    )

    if st.button("Generate Report", type="primary"):

        try:

            with st.spinner("Generating report..."):

                result = create_report(
                    report_format,
                    include_charts,
                    include_sources
                )

            st.success("Report generated successfully!")

            filename = result.get("filename")

            report_path = result.get("report_path")

            if not filename and report_path:
                filename = Path(report_path).name

            if filename:

                report_bytes = download_report(filename)

                mime_types = {
                    "pdf": "application/pdf",
                    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    "csv": "text/csv"
                }

                st.download_button(
                    label="⬇️ Download Report",
                    data=report_bytes,
                    file_name=filename,
                    mime=mime_types[report_format]
                )

            else:
                st.json(result)
                st.warning(
                    "Backend did not return a report filename. "
                    "Check your report API response."
                )

        except Exception as e:

            st.error(
                f"Report generation failed: {api_error_message(e)}"
            )


st.sidebar.divider()

st.sidebar.caption(
    "Agentic RAG & Data Analysis Copilot"
)

st.sidebar.caption(
    "Powered by FastAPI · LangGraph · PostgreSQL · ChromaDB"
)
