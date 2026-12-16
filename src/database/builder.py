from src.database.tables import Hr_data,CandidateResult
from ulits.helpers import get_session
from src.core.logger import get_logger

logger=get_logger("DB-Bulider")
SessionLocal,Base,_=get_session()

def save_hr_data(hr_user_id:str,thread_id:str,job_description:str):
    db = SessionLocal()
    try:
        batch=Hr_data(hr_user_id=hr_user_id,thread_id=thread_id,job_description=job_description,status="processing")
        db.add(batch)
        db.commit()
        logger.info("hr_data is saved")
        db.refresh(batch)
        return batch.id
    except Exception as e:
        logger.error(f"we have error in save_hr_data: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def save_candidate_data(batch_id:str,
                    candidate_name:str,
                    candidate_email:str,
                    body:str,
                    subject:str,
                    scan_summary:str,
                    is_accepted:bool,
                    techincal_questions: list[str] | None = None,
                    cv_text: str | None = None,
                    hr_decision: str = "approved",
                    email_sent: bool = False):
    try:
    
        db=SessionLocal()
        record=CandidateResult(batch_id=batch_id,
                    cv_text=cv_text,
                    candidate_name=candidate_name,
                    candidate_email=candidate_email,
                    scan_summary=scan_summary,
                    is_accepted=is_accepted,
                    techincal_questions=techincal_questions,
                    email_draft=email_draft,
                    hr_decision=hr_decision,
                    email_sent=email_sent)

        db.add(record)
        db.commit()
        logger.info("candidate data is saved")
        db.refresh(record)
        return record.id
    except Exception as e:
        logger.error(f"we have errro in save_candidate_data: {e}")
        db.rollback()
        raise
    finally:
        db.close()
        


