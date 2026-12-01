import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def get_structred_llm(model_name: str, schema):
    llm = ChatOpenAI(
        model=model_name,
        api_key=os.getenv("API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        temperature=0,
        max_retries=3,
    )
    return llm.with_structured_output(schema)