
import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Powered Knowledge Assistant")
st.write("Upload a PDF document and ask questions using Gemini AI.")

st.divider()

st.header("1. Upload your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:
    if st.button("Upload and Process PDF"):
        try:
            with st.spinner("Processing your document..."):
                response = requests.post(
                    f"{API_URL}/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    },
                    timeout=120
                )

            if response.status_code == 200:
                result = response.json()
                st.success("PDF uploaded successfully!")
                st.json(result)
            else:
                st.error(response.text)

        except requests.RequestException as error:
            st.error(f"API connection failed: {error}")

st.divider()

st.header("2. Ask a Question")

question = st.text_input(
    "Enter your question about the uploaded PDF"
)

if st.button("Ask Gemini AI"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Gemini AI is generating your answer..."):
                response = requests.get(
                    f"{API_URL}/ask",
                    params={"question": question},
                    timeout=120
                )

            if response.status_code == 200:
                result = response.json()

                st.subheader("AI Answer")
                st.write(result["answer"])

                st.subheader("Source Documents")
                for index, source in enumerate(
                    result.get("sources", []),
                    start=1
                ):
                    st.write(f"**Source {index}:**")
                    st.write(source)

            else:
                st.error(response.text)

        except requests.RequestException as error:
            st.error(f"API connection failed: {error}")

st.divider()

st.caption("Powered by Python, FastAPI, ChromaDB and Google Gemini.")

