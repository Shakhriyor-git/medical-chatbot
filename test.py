from dotenv import load_dotenv
import os

load_dotenv()

pinecone_key = os.getenv("PINECONE_API_KEY")
openai_key = os.getenv("OPENAI_API_KEY")

print("Pinecone key bormi?:", "Ha ✅" if pinecone_key else "Yo'q ❌")
print("OpenAI key bormi?:", "Ha ✅" if openai_key else "Yo'q ❌")