from src.database.tables import Hr_data, CandidateResult
from ulits.helpers import get_session
from src.core.logger import get_logger

logger = get_logger("DB-Builder")
SessionLocal, _, _ = get_session()


def save_hr_data(hr_user_id: str, thread_id: str, job_description: str):
    db = SessionLocal()
    try:
        batch = Hr_data(
            hr_user_id=hr_user_id,
            thread_id=thread_id,
            job_description=job_description,
            status="processing",
        )
        db.add(batch)
        db.commit()
        logger.info("hr_data is saved")
        db.refresh(batch)
        return batch.id
    except Exception as e:
        db.rollback()
        logger.error(f"Error saving HR data: {e}")
        raise
    finally:
        db.close()


def save_candidate_data(
    batch_id: str,
    candidate_name: str,
    candidate_email: str,
    body: str,
    subject: str,
    scan_summary: str,
    is_accepted: bool,
    techincal_questions: list[str] | None = None,
    cv_text: str | None = None,
    hr_decision: bool = False,
    email_sent: bool = False,
) -> int:
    db = SessionLocal()
    try:
        record = CandidateResult(
            batch_id=batch_id,
            cv_text=cv_text,
            candidate_name=candidate_name,
            candidate_email=candidate_email,
            scan_summary=scan_summary,
            is_accepted=is_accepted,
            techincal_questions=techincal_questions,
            subject=subject,
            body=body,
            hr_decision=hr_decision,
            email_sent=email_sent,
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        logger.info("Candidate data is saved")
        return record.id
    except Exception as e:
        db.rollback()
        logger.error(f"Error saving candidate data: {e}")
        raise
    finally:
        db.close()


def update_candidate_data(
    batch_id: str,
    candidate_email: str,
    subject: str,
    body: str,
    hr_decision: bool,
    email_sent: bool = False,
) -> int:
    db = SessionLocal()
    try:
        candidate = (
            db.query(CandidateResult)
            .filter(
                CandidateResult.batch_id == batch_id,
                CandidateResult.candidate_email == candidate_email,
            )
            .one_or_none()
        )

        if candidate is None:
            raise ValueError(
                f"Candidate not found in batch {batch_id}: {candidate_email}"
            )

        candidate.subject = subject
        candidate.body = body
        candidate.email_sent = email_sent
        candidate.hr_decision = hr_decision
        db.commit()
        db.refresh(candidate)
        logger.info(
            f"Updated candidate {candidate_email} in batch {batch_id} "
            f"(hr_decision={hr_decision}, email_sent={email_sent})"
        )
        return candidate.id
    except Exception as e:
        db.rollback()
        logger.error(
            f"Error updating candidate {candidate_email} in batch {batch_id}: {e}"
        )
        raise
    finally:
        db.close()
