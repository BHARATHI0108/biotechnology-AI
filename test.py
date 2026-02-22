import google.generativeai as genai

# 🔑 Replace with your Gemini API key
genai.configure(api_key="AIzaSyCWJmRwbh5SpTOqlAH7XOcxWq-7GBVnNVE")

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# Send test prompt
response = model.generate_content("Say hello and confirm API is working.")

# Print response
print("\nGemini Response:")
print(response.text)