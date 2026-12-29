# AI Code Reviewer

Reviews code for bugs, security, performance and structure using a local model through Ollama.
Python files also get quick rule-based checks built on `ast`.

## Run
    pip install -r requirements.txt
    ollama pull mistral
    streamlit run app.py

## Test
    pip install pytest
    pytest

## Limitations
AI reviews can be wrong, so verify suggestions. Large files may exceed the model's context window.
