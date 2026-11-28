import os
from datetime import datetime

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAi
from langchain.agents import create_agent
load_dotenv()

GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')

def get_date():
    """" Get current date """
    return datetime.now().strftime("%m/%d/%Y")

llm=ChatGoogleGenerativeAi(model="gemini-3-flash-preview")

agent = create_agent(model=llm,tools=[get_date])