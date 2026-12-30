
from backend.rag_engine import retrieve_relevant_chunks

resume = """
Python, SQL, FastAPI, and MySQL.

Project: Crop Disease Detection.
Developed using Python, TensorFlow and MobileNetV2.
Used Streamlit for deployment.

Project: Finance Agent.
Developed using Python, Gemini API and Scikit-learn.
Created a financial chatbot and stock prediction system.
"""

question = "Explain my crop disease detection project."

results = retrieve_relevant_chunks(
    resume,
    question
)

print("Retrieved Resume Sections:")

for result in results:
    print("--------------------")
    print(result)
