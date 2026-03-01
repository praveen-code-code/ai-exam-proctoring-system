

import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()




GROQ_API_KEY = os.getenv("DEFAULT_GROQ_API_KEY")

# Updated models per Groq deprecations
# Reference: console docs indicate llama3-* are decommissioned; use llama-3.1 family
llm = ChatGroq(groq_api_key=GROQ_API_KEY, model="llama-3.1-8b-instant")
code_llm = ChatGroq(groq_api_key=GROQ_API_KEY, model="llama-3.3-70b-versatile")
