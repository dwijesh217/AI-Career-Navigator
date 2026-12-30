from backend.ai_recommender import client

print("Testing Gemini Flash-Lite...")

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply with only SUCCESS."
    )
    print(response.text)

except Exception as error:
    print("Error:", error)