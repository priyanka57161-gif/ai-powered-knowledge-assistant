🤖 AI-Powered Knowledge Assistant

An AI-powered PDF question-answering application that enables users to upload research papers and ask natural-language questions. The application retrieves relevant document text and uses Google Gemini AI to generate context-based answers.

🚀 Live Project Links

- Frontend Live Demo: https://ai-powered-knowledge-assistant-e8ncq7rtxxqk5mpkmx6e7f.streamlit.app/
- Backend API: https://ai-powered-knowledge-assistant-wgrk.onrender.com
- Backend Health Check: https://ai-powered-knowledge-assistant-wgrk.onrender.com/health
- API Documentation: https://ai-powered-knowledge-assistant-wgrk.onrender.com/docs
- GitHub Repository: https://github.com/priyanka57161-gif/ai-powered-knowledge-assistant

📌 Project Overview

The AI-Powered Knowledge Assistant simplifies document analysis by allowing users to interact with PDF documents through natural-language questions.

Users can upload a research paper or PDF document and ask questions about its content. The application extracts text, divides it into smaller chunks, retrieves relevant information using keyword-based search, and generates answers using Google Gemini AI.

✨ Key Features

- PDF document upload and processing.
- Text extraction using PyPDF.
- Automatic text chunking.
- Keyword-based information retrieval.
- AI-powered question answering using Google Gemini.
- Context-based response generation.
- Retrieved source text display.
- PDF validation and file size restrictions.
- FastAPI backend integration.
- Interactive Streamlit frontend.
- Independent frontend and backend deployment.

🛠️ Technologies Used

Category| Technologies
Programming Language| Python
Frontend| Streamlit
Backend| FastAPI
AI Integration| Google Gemini API
PDF Processing| PyPDF
API Communication| REST API, Requests
Deployment| Streamlit Community Cloud, Render
Containerization| Docker
Version Control| Git, GitHub

🏗️ System Architecture

1. PDF Upload: The user uploads a PDF through the Streamlit interface.
2. API Request: The frontend sends the PDF to the FastAPI backend.
3. PDF Processing: PyPDF extracts text from the uploaded document.
4. Text Chunking: Extracted text is divided into smaller chunks.
5. Information Retrieval: A keyword-based retrieval system identifies relevant chunks.
6. AI Processing: Retrieved context and the user's question are sent to Google Gemini AI.
7. Answer Generation: Gemini generates an answer based on the provided document context.
8. Result Display: The frontend displays the generated answer and retrieved source text.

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

2. Navigate to the Project Directory

cd ai-powered-knowledge-assistant

3. Install Dependencies

pip install -r requirements.txt

4. Configure Gemini API Key

Create a ".env" file in the project root directory:

GEMINI_API_KEY=your_gemini_api_key

Never commit API keys or sensitive credentials to GitHub.

5. Run the Backend

uvicorn app.main:app --reload

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

6. Run the Frontend

streamlit run frontend/streamlit_app.py

🧪 Testing and Validation

The application was manually tested using the research paper:

Attention Is All You Need

Test scenarios included:

- PDF upload and text extraction.
- Document chunk creation.
- Transformer architecture questions.
- Encoder and decoder architecture questions.
- Self-attention mechanism questions.
- Gemini-based answer generation.

Observed Result: Successfully uploaded the research paper and generated relevant answers using retrieved document content.

☁️ Deployment

The application uses a separate frontend and backend deployment architecture.

Component| Platform
Frontend| Streamlit Community Cloud
Backend| Render
AI Model| Google Gemini
Backend Runtime| Docker

⚠️ Current Implementation Notes

- Document retrieval currently uses keyword-based search, not embedding-based semantic search.
- Uploaded document chunks are stored in application memory.
- Documents need to be uploaded again after backend restarts or redeployment.
- Render's free instance may spin down after inactivity, causing initial request delays.

🔮 Future Enhancements

- Semantic search using text embeddings.
- Persistent document storage.
- Support for multiple document formats.
- Multiple PDF document management.
- Conversation history.
- Improved source references and retrieval accuracy.

👩‍💻 Author

Priyanka Erla

GitHub: https://github.com/priyanka57161-gif

---

⭐ If you find this project useful, explore the repository and share your feedback.
