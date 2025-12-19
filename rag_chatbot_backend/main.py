from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from qdrant_client import QdrantClient
import os

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# Add CORS middleware to allow requests from the Docusaurus frontend
origins = [
    "http://localhost:3000",  # Docusaurus development server
    # You might need to add your production Docusaurus URL here later
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Qdrant client (for now, an in-memory client for simplicity)
qdrant_client = QdrantClient(":memory:")

# Placeholder for Google AI Platform client or RAG specific client
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# if not GOOGLE_API_KEY:
#     raise ValueError("GOOGLE_API_KEY not found in environment variables")
# Further initialization for Google AI Platform would go here

class ChatRequest(BaseModel):
    query: str

@app.get("/")
def read_root():
    return {"Hello": "World from FastAPI!"}

@app.post("/chat")
async def chat_with_rag(request: ChatRequest):
    user_query = request.query
    
    # Placeholder for actual RAG logic
    # In a real scenario:
    # 1. Convert user_query to vector using an embedding model (e.g., Google's)
    # 2. Search Qdrant for relevant document chunks
    # 3. Combine chunks with user_query and send to a large language model (e.g., Google's Gemini)
    # 4. Return the generated response

    # Simulate a response based on the query
    if "hello" in user_query.lower():
        response = "Hello there! How can I help you with Physical AI and Humanoid Robotics today?"
    elif "physical ai" in user_query.lower():
        response = "Physical AI is an exciting field focusing on embodied intelligence and how AI can interact with the physical world through robotics."
    elif "humanoid robotics" in user_query.lower():
        response = "Humanoid robotics involves creating robots that resemble and mimic human actions and capabilities, often used for complex tasks in human environments."
    else:
        response = f"I'm currently a placeholder RAG chatbot. You asked: '{user_query}'. Please implement my RAG logic to get more specific answers!"
    
    return {"response": response}
