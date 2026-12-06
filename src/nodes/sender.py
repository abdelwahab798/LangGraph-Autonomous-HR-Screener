from src.core.state import WorkerState
from src.core.logger import get_logger
from src.database.builder import save_candidate_data
logger = get_logger("EmailNodes")

def accepted_email_node(state: WorkerState) -> dict:
    worker_id = state["worker_id"]
    candidate_name = state["candidate_name"]
    candidate_email = state["candidate_email"]
    scan_summary = state["scan_summary"]
    technical_questions = state["techincal_questions"]
    batch_id=state["batch_id_data"]
    cv_data=state["cv_data"]
    is_accepted= state["is_accepted"]
    

    accepted_email = f"""Subject: Interview Invitation – Technical Round | {candidate_name}

Dear {candidate_name},

Thank you for applying and sharing your profile with us. We were impressed by your background and technical experience, particularly:
{scan_summary}

We would like to invite you to the next stage of our hiring process, which will be a technical interview with our engineering team to discuss your projects and technical expertise in greater detail.

Please reply to this email with your availability over the next few days so we can schedule a convenient time slot.

Looking forward to speaking with you.

Best regards,
Talent Acquisition Team
"""

    finding = {
        "worker_id": worker_id,
        "is_accepted":True,
        "candidate_name": candidate_name,
        "candidate_email": candidate_email,
        "scan_summary": scan_summary,
        "techincal_questions": technical_questions,
        "email_draft": accepted_email,
        "batch_id_data": batch_id,
        "cv_data":cv_data
    }

    save_candidate_data(batch_id=batch_id,                  candidate_name=candidate_name,
    candidate_email=candidate_email,
    email_draft=accepted_email,
    techincal_questions=technical_questions,
    cv_text=cv_data,
    is_accepted=is_accepted,scan_summary=scan_summary)



    logger.info(f"[Worker {worker_id}] Accepted email & interview pack ready for {candidate_name}, batch_id: {batch_id}")
    return {
        "accepted_email": accepted_email,
        "worker_findings": [finding],
    }


def rejection_email_node(state: WorkerState) -> dict:
    worker_id = state["worker_id"]
    candidate_name = state["candidate_name"]
    candidate_email = state["candidate_email"]
    scan_summary = state["scan_summary"]
    batch_id=state["batch_id_data"]
    cv_data=state["cv_data"]

    reject_email = f"""Subject: Application Update | {candidate_name}

Dear {candidate_name},

Thank you for taking the time to apply and share your CV with us. We truly appreciate your interest in joining our team.

After carefully reviewing your profile against the requirements for this role, we have decided not to move forward with your application at this stage. To help with your future applications, here is a brief summary of the key gaps we noticed relative to this specific position:
{scan_summary}

We encourage you to keep building on your current strengths and apply again for future openings that align closely with your experience. We wish you the very best in your job search and career ahead.

Best regards,
Talent Acquisition Team
"""

    finding = {
        "worker_id": worker_id,
        "is_accepted":False,
        "candidate_name": candidate_name,
        "candidate_email": candidate_email,
        "scan_summary": scan_summary,
        "technical_questions": [],
        "email_draft": reject_email,
    }

    save_candidate_data(batch_id=batch_id,                  candidate_name=candidate_name,
        candidate_email=candidate_email,
        email_draft=reject_email,
        cv_text=cv_data,is_accepted=False,scan_summary=scan_summary,techincal_questions=[])

    logger.info(f"[Worker {worker_id}] Rejection email ready for {candidate_name}., batch_id: {batch_id}")
    return {
        "rejection_email": reject_email,
        "worker_findings": [finding],
    }