🤖 AI-Powered Knowledge Assistant

An AI-powered document question-answering application that allows users to upload PDF documents and ask questions using Google Gemini AI. The system retrieves relevant information from uploaded documents and generates context-based answers.

🚀 Live Demo

- Frontend (Streamlit): "Open Live Application" (PASTE_YOUR_STREAMLIT_URL_HERE)
- Backend API (Render): https://ai-powered-knowledge-assistant-wgrk.onrender.com
- GitHub Repository: https://github.com/priyanka57161-gif/ai-powered-knowledge-assistant

📌 Project Overview

The AI-Powered Knowledge Assistant simplifies document analysis by enabling users to interact with PDF files through natural-language questions.

Instead of manually searching lengthy documents, users can upload a PDF and receive answers based on the document's content.

The application integrates document processing, text chunking, information retrieval, and Google Gemini AI to provide relevant responses.

✨ Key Features

- PDF document upload and processing.
- Text extraction from PDF files.
- Automatic text chunking for document processing.
- Relevant information retrieval using keyword-based search.
- AI-powered question answering using Google Gemini.
- Context-based responses grounded in uploaded documents.
- Source text display for retrieved information.
- FastAPI backend integration.
- Interactive Streamlit user interface.
- File validation and upload size restrictions.

🛠️ Technologies Used

Category| Technologies
Programming Language| Python
Frontend| Streamlit
Backend| FastAPI
AI Integration| Google Gemini API
PDF Processing| PyPDF
API Communication| REST API, Requests
Deployment| Streamlit Community Cloud, Render
Version Control| Git, GitHub

🏗️ System Architecture

1. User uploads a PDF document through the Streamlit interface.
2. FastAPI receives and validates the uploaded document.
3. PyPDF extracts text from the PDF.
4. Extracted text is divided into smaller chunks.
5. The vector store performs keyword-based retrieval of relevant chunks.
6. Relevant context is sent to Google Gemini AI.
7. Gemini generates an answer based on the retrieved document content.
8. The answer and source text are displayed in Streamlit.

📂 Project Structure

ai-powered-knowledge-assistant/
│
├── app/
│   ├── main.py
│   ├── document_processor.py
│   ├── vector_store.py
│   └── qa_engine.py
│
├── frontend/
│   └── streamlit_app.py
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/priyanka57161-gif/ai-powered-knowledge-assistant.git

2. Navigate to the Project

cd ai-powered-knowledge-assistant

3. Install Dependencies

pip install -r requirements.txt

4. Configure Gemini API Key

Create a ".env" file and add:

GEMINI_API_KEY=your_gemini_api_key

Never commit API keys or sensitive credentials to GitHub.

5. Run the Backend

uvicorn app.main:app --reload

Backend API documentation:

http://127.0.0.1:8000/docs

6. Run the Frontend

streamlit run frontend/streamlit_app.py

🧪 Testing and Validation

The application was manually tested using the research paper:

Attention Is All You Need

Testing included:

- PDF upload and text extraction.
- Document chunk creation.
- Transformer architecture questions.
- Encoder and decoder architecture questions.
- Self-attention-related questions.
- Gemini-generated answers based on retrieved document context.

Observed Result: Successfully uploaded the PDF and received relevant answers based on its content.

☁️ Deployment

The application uses a separate frontend and backend deployment architecture:

- Frontend: Streamlit Community Cloud
- Backend: Render
- AI Model: Google Gemini

The backend exposes API endpoints for health checks, PDF uploads, and question answering.

🔮 Future Enhancements

- Support for multiple document formats.
- Improved semantic document retrieval.
- Persistent document storage.
- Conversation history.
- Enhanced source references.
- Advanced document search capabilities.

👩‍💻 Author

Priyanka Erla

GitHub: https://github.com/priyanka57161-gif

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.
