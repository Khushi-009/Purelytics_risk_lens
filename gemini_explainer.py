import google.generativeai as genai

genai.configure(
    api_key="YOUR_GEMINI_KEY"
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

prompt = """
Product:
Kerala Banana Chips

Lens:
Heart Health

Ingredients:
TBHQ
Invert Sugar

Explain why score should decrease.
"""

response = model.generate_content(prompt)

print(response.text)