from google import genai
import app.config as config

client = genai.Client(api_key=config.GEMINI_API_KEY)

models = client.models.list()

for model in models:
    print(model.name)