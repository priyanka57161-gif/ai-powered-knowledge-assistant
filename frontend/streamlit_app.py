import streamlit as st
import requests

API_URL = "https://ai-powered-knowledge-assistant-wgrk.onrender.com"

st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Powered Knowledge Assistant")
st.markdown(
    "Upload your PDF documents and ask questions "
    "using Google Gemini AI."
)

st.divider()

# Backend connection check
with st.spinner("Connecting to backend..."):
    try:
        health_response = requests.get(
            f"{API_URL}/health",
            timeout=90
        )
        backend_online = health_response.status_code == 200
    except requests.RequestException:
        backend_online = False

if backend_online:
    st.success("Backend connected successfully!")
else:
    st.warning(
        "Backend is waking up or temporarily unavailable. "
        "Please try again in a moment."
    )

st.divider()

# PDF Upload
st.header("📄 1. Upload Your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"],
    help="Upload a PDF file containing readable text."
)

if uploaded_file is not None:
    st.info(f"Selected file: {uploaded_file.name}")

    if st.button(
        "Upload and Process PDF",
        type="primary",
        disabled=not backend_online
    ):
        if uploaded_file.size == 0:
            st.error("The selected PDF is empty.")

        elif uploaded_file.size > 10 * 1024 * 1024:
            st.error("File size must not exceed 10 MB.")

        else:
            try:
                with st.spinner(
                    "Uploading and processing your PDF..."
                ):
                    response = requests.post(
                        f"{API_URL}/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                "application/pdf"
                            )
                        },
                        timeout=180
                    )

                if response.status_code == 200:
                    result = response.json()

                    st.success("PDF processed successfully!")

                    st.write("**Document Details**")
                    st.write(
                        f"Filename: {result['filename']}"
                    )
                    st.write(
                        f"Total Characters: "
                        f"{result['total_characters']}"
                    )
                    st.write(
                        f"Total Chunks: {result['total_chunks']}"
                    )

                    st.session_state["document_uploaded"] = True

                else:
                    st.error(
                        f"Upload failed: {response.text}"
                    )

            except requests.RequestException as error:
                st.error(f"Backend connection error: {error}")

st.divider()

# Question Answering
st.header("💬 2. Ask Questions")

question = st.text_input(
    "Enter your question about the uploaded PDF",
    placeholder="Example: What is the main topic of this document?"
)

if st.button(
    "Ask Gemini AI",
    type="primary",
    disabled=not backend_online
):
    if not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            with st.spinner(
                "Searching the document and generating an answer..."
            ):
                response = requests.get(
                    f"{API_URL}/ask",
                    params={"question": question},
                    timeout=180
                )

            if response.status_code == 200:
                result = response.json()

                st.success("Answer generated successfully!")

                st.subheader("🤖 AI Answer")
                st.write(result["answer"])

                sources = result.get("sources", [])

                if sources:
                    with st.expander("View Source Text"):
                        for index, source in enumerate(
                            sources,
                            start=1
                        ):
                            st.markdown(f"**Source {index}**")
                            st.write(source)
                else:
                    st.info("No source text was found.")

            else:
                st.error(
                    f"Question failed: {response.text}"
                )

        except requests.RequestException as error:
            st.error(f"Backend connection error: {error}")

st.divider()

st.caption(
    "Powered by Python, Streamlit, FastAPI and Google Gemini AI."
)
