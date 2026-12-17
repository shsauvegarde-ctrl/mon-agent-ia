import os
from google import genai

client = genai.Client(api_key=os.environ["AI_API_KEY"])
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Dis bonjour en une courte phrase et confirme que l'agent est prêt."
)
print(response.text)
