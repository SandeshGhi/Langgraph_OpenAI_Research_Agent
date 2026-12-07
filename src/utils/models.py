from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm = ChatOpenAI(model="gpt-4o", temperature=0)