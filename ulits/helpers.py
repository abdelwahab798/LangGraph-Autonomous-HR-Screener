import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_session():
    return SessionLocal,Base,engine

def init_db():
    from src.database.tables import Hr_data,CandidateResult
    Base.metadata.create_all(bind=engine)


def get_structred_llm(model_name: str, schema):
    llm = ChatOpenAI(
        model=model_name,
        api_key=os.getenv("API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        temperature=0,
        max_retries=3,
        max_tokens=8000,
    )
    return llm.with_structured_output(schema)