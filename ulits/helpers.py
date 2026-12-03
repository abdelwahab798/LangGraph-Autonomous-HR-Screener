import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from sqlalchemy import create_engine, engine
from sqlalchemy.orm import declarative_base, sessionmaker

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

def get_session():
    DATABASE_URL = os.getenv("DATABASE_URL")
    engine = create_engine(DATABASE_URL, pool_pre_ping=True)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base = declarative_base()
    return SessionLocal,declarative_base,engine


def init_db():
    Base,_,engine=get_session()
    Base.metadata.create_all(bind=engine)

