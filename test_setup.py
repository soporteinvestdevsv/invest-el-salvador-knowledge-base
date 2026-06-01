import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables from the .env file
load_dotenv()

# Initialize the Gemini model
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# Test a simple prompt
try:
    print("Testing connection to Gemini API...")
    response = llm.invoke("Say 'Setup successful!'")
    print("\n🎉 SUCCESS! Gemini responded:")
    print(response.content)
except Exception as e:
    print("\n❌ Error during setup verification. Did you replace the API key in the .env file?")
    print(e)
