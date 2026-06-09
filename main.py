import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

app = FastAPI(title="Chatbot API")

# Mount the static directory to serve HTML, CSS, JS
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize LangChain
try:
    llm = ChatGroq(model="llama-3.1-8b-instant")
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful and intelligent AI assistant."),
        ("user", "{input}")
    ])
    output_parser = StrOutputParser()
    chain = prompt_template | llm | output_parser
except Exception as e:
    print(f"Error initializing LangChain: {e}")
    chain = None

class ChatRequest(BaseModel):
    message: str

@app.get("/", response_class=HTMLResponse)
async def get_index():
    with open("static/index.html", "r") as f:
        return f.read()

@app.post("/chat")
async def chat(request: ChatRequest):
    if not chain:
        return {"response": "Error: Chatbot model is not initialized properly. Check your API keys."}
        
    try:
        response = chain.invoke({"input": request.message})
        return {"response": response}
    except Exception as e:
        return {"response": f"Error: {str(e)}"}
