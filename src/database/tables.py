from ulits.helpers import get_session
import uuid
from datetime import datetime, timezone
from sqlalchemy import (Column,Integer,String,Boolean,Text,DateTime,
ForeignKey,)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

SessionLocal,Base,_=get_session()

class Hr_data(Base):
    __tablename__="hr_data"
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    hr_user_id = Column(String(100), nullable=False, index=True)
    thread_id = Column(String(100), unique=True, nullable=False, index=True)
    job_description = Column(Text, nullable=False)
    status = Column(String(50), default="processing") 
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    candidates = relationship("CandidateResult", back_populates="batch", cascade="all, delete-orphan")


class CandidateResult(Base):
    __tablename__="candidates_result"
    id=Column(Integer,index=True,primary_key=True)
    batch_id = Column(String(36), ForeignKey("hr_data.id"), nullable=False, index=True)
    cv_text = Column(Text, nullable=True)
    candidate_name=Column(String(300),nullable=False)
    candidate_email=Column(String(300),nullable=False)
    scan_summary=Column(Text,nullable=False)
    is_accepted=Column(Boolean,nullable=False)
    techincal_questions=Column(JSONB,default=list)
    body=Column(Text,nullable=False)
    subject=Column(Text,nullable=False)
    hr_decision = Column(Boolean, default=False)
    email_sent=Column(Boolean,nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    batch = relationship("Hr_data", back_populates="candidates")

    




