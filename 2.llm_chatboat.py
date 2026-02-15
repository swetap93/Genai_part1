from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
from sqlalchemy import true
load_dotenv()
import streamlit as st

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash", 
                           temperature=0.7, 
                           api_key=GOOGLE_API_KEY)

print("---------------starting conversation------------------")
while True:
    user_input=input("User: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": user_input}
    ]
    response=llm.invoke(messages)