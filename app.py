import requests
import streamlit as st

from reviewer import ai_review, static_checks

EXTENSIONS = {"py": "Python", "js": "JavaScript", "java": "Java", "c": "C", "cpp": "C++"}

st.set_page_config(page_title="AI Code Reviewer", layout="wide")
st.title("AI Code Reviewer")
st.caption("Runs on your own machine with Ollama. Your code is not sent to a cloud service.")

model = st.sidebar.text_input("Ollama model", "mistral")
uploaded = st.file_uploader("Upload a code file", type=list(EXTENSIONS))

if uploaded:
    code = uploaded.getvalue().decode("utf-8", errors="replace")
    language = EXTENSIONS[uploaded.name.rsplit(".", 1)[-1].lower()]
    st.code(code, language=language.lower(), line_numbers=True)
else:
    language = st.selectbox("Language", list(EXTENSIONS.values()))
    code = st.text_area("Or paste your code", height=300)

if st.button("Review code", type="primary"):
    if not code.strip():
        st.warning("Add some code first.")
        st.stop()

    if language == "Python":
        st.subheader("Quick checks")
        issues = static_checks(code)
        for issue in issues:
            st.warning(issue)
        if not issues:
            st.success("No issues found by the quick checks.")

    st.subheader("AI review")
    try:
        with st.spinner("Reviewing..."):
            review = ai_review(code, language, model)
    except requests.ConnectionError:
        st.error("Can't reach Ollama. Start the Ollama app, then try again.")
    except requests.RequestException as e:
        st.error(f"Review failed: {e}. Check that you ran: ollama pull {model}")
    else:
        st.markdown(review)
        st.download_button("Download review", review, "review.md")
