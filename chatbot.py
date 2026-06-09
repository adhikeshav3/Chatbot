import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from a .env file
load_dotenv()

def start_chat():
    print("Initializing Chatbot (Type 'exit' or 'quit' to stop)...")
    print("Note: Make sure you have set the GROQ_API_KEY environment variable.\n")
    
    # 1. Choose the language model
    # We are using LLaMA 3.1 8B via Groq for ultra-fast generation
    try:
        llm = ChatGroq(model="llama-3.1-8b-instant")
    except Exception as e:
        print(f"Failed to initialize LLM. Did you set GROQ_API_KEY? Error: {e}")
        return

    # 2. Create a prompt template. 
    # Since it has no memory, we only pass the current user input.
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant."),
        ("user", "{input}")
    ])
    
    # 3. Create the output parser
    output_parser = StrOutputParser()
    
    # 4. Construct the chain
    chain = prompt | llm | output_parser
    
    while True:
        try:
            user_input = input("\nYou: ")
        except EOFError:
            break

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
            
        if not user_input.strip():
            continue
            
        # Invoke the chain without providing past history/memory
        try:
            response = chain.invoke({"input": user_input})
            print(f"Bot: {response}")
        except Exception as e:
            print(f"Error communicating with the model: {e}")

if __name__ == "__main__":
    start_chat()
