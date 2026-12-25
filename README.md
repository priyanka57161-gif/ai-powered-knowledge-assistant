🤖 AI-Powered Knowledge Assistant

📌 Project Overview

AI-Powered Knowledge Assistant is an intelligent document question-answering application developed using Python, FastAPI, Streamlit, ChromaDB, and Google Gemini AI.

The application allows users to upload PDF documents and ask questions based on their content. It uses Retrieval-Augmented Generation (RAG), semantic search, and vector embeddings to retrieve relevant information and generate context-aware answers.

🚀 Key Features

- PDF document upload and processing.
- Automatic text extraction from PDF files.
- Text splitting into smaller overlapping chunks.
- Semantic embeddings using Sentence Transformers.
- Vector storage and retrieval using ChromaDB.
- AI-powered question answering using Google Gemini AI.
- Context-based answers using retrieved document content.
- Relevant source content display.
- REST API development using FastAPI.
- Interactive user interface using Streamlit.
- PDF file validation and error handling.
- Automated testing using Pytest.
- Continuous Integration using GitHub Actions.
- Docker support for application containerization.

🏗️ System Architecture

1. User uploads a PDF document through the Streamlit interface.
2. FastAPI receives and validates the uploaded PDF.
3. PyPDF extracts text from the document.
4. Extracted text is divided into smaller chunks.
5. Sentence Transformers generates vector embeddings.
6. ChromaDB stores document chunks and their embeddings.
7. User enters a question through the application.
8. Semantic search retrieves relevant document chunks.
9. Google Gemini AI generates an answer using the retrieved context.
10. The application displays the generated answer and relevant source content.

🛠️ Technologies Used

- Python 3.11
- FastAPI
- Uvicorn
- Streamlit
- Google Gemini AI
- Retrieval-Augmented Generation (RAG)
- ChromaDB
- Sentence Transformers
- PyPDF
- Requests
- Pytest
- GitHub Actions
- Docker
- Python-dotenv
- REST APIs

📁 Project Structure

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
│   ├── test_document_processor.py
│   └── test_qa_engine.py
│
├── data/
│   ├── uploads/
│   └── chroma_db/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md

⚙️ Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/priyanka57161-gif/ai-powered-knowledge-assistant.git
cd ai-powered-knowledge-assistant

Step 2: Create a Virtual Environment

python -m venv venv

Step 3: Activate the Virtual Environment

Windows:

venv\Scripts\activate

Linux / macOS:

source venv/bin/activate

Step 4: Install Dependencies

pip install -r requirements.txt

Step 5: Configure Gemini API Key

Create an environment variable named "GEMINI_API_KEY" and set it to your Google AI Studio API key.

Windows PowerShell:

$env:GEMINI_API_KEY="YOUR_API_KEY"

Linux / macOS:

export GEMINI_API_KEY="YOUR_API_KEY"

Never upload your actual API key to GitHub.

Step 6: Run the FastAPI Backend

uvicorn app.main:app --reload

Backend URL: http://localhost:8000

API Documentation: http://localhost:8000/docs

Step 7: Run the Streamlit Frontend

Open another terminal and execute:

streamlit run frontend/streamlit_app.py

Open the Streamlit URL displayed in the terminal.

🔗 API Endpoints

HTTP Method| Endpoint| Description
GET| "/"| Check application status
GET| "/health"| Check API health
POST| "/upload"| Upload and process PDF documents
GET| "/ask"| Ask questions about uploaded documents

🧪 Testing

Run the automated test suite:

python -m pytest tests/ -v

Test Coverage

- Text chunking functionality.
- Empty text validation.
- Invalid chunk size validation.
- Invalid overlap validation.
- Missing PDF file handling.
- Invalid file format handling.
- Document storage functionality.
- Empty question validation.
- Missing Gemini API key validation.

🔄 Continuous Integration

GitHub Actions automatically executes the Python test suite when code is pushed to the main branch or a pull request is created.

CI Workflow

1. Checks out the repository.
2. Sets up Python 3.11.
3. Installs project dependencies.
4. Executes automated tests using Pytest.
5. Reports the workflow status.

🔐 Security and Validation

- API keys are configured using environment variables.
- Sensitive files are excluded through ".gitignore".
- Uploaded files are validated before processing.
- PDF uploads are restricted to a maximum size of 10 MB.
- Unique identifiers are generated for uploaded documents.
- Uploaded temporary PDF files are removed after processing.

🎯 Project Objectives

- Simplify information retrieval from PDF documents.
- Apply Retrieval-Augmented Generation for document-based question answering.
- Integrate semantic search with vector databases.
- Generate context-aware responses using Generative AI.
- Develop a practical full-stack AI application.
- Implement automated testing and CI workflows.

💡 Future Enhancements

- Support for multiple document formats.
- Conversation history and chat memory.
- User authentication and authorization.
- Cloud-based deployment.
- Document management dashboard.
- Advanced document retrieval and ranking.

👩‍💻 Developer

Priyanka Erla

GitHub Profile: https://github.com/priyanka57161-gif

Project Repository: https://github.com/priyanka57161-gif/ai-powered-knowledge-assistant

⭐ Conclusion

This project demonstrates the practical implementation of Generative AI, Retrieval-Augmented Generation, semantic search, vector databases, REST API development, frontend integration, automated testing, and CI/CD.

Built with Python, FastAPI, Streamlit, ChromaDB, Sentence Transformers, and Google Gemini AI.
