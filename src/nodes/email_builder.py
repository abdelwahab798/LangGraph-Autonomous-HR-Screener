from src.core.state import WorkerState
from src.core.logger import get_logger
from src.database.builder import save_candidate_data

logger = get_logger("Email_Builder")

def build_accept_email(state: WorkerState) -> dict:
    worker_id = state["worker_id"]
    candidate_name = state["candidate_name"]
    scan_summary = state["scan_summary"]
    batch_id=state["batch_id_data"]
    candidate_email = state["candidate_email"]
    techincal_questions=state["techincal_questions"]
    cv_text=state["cv_data"]
    is_accepted=state["is_accepted"]

    
    subject=f"Technical Interview Invitation - {candidate_name}"
    body = f"""
Dear {candidate_name},

Thank you for applying and sharing your profile with us. We were impressed by your background and technical experience, particularly:
{scan_summary}

We would like to invite you to the next stage of our hiring process, which will be a technical interview with our engineering team to discuss your projects and technical expertise in greater detail.

Please reply to this email with your availability over the next few days so we can schedule a convenient time slot.

Looking forward to speaking with you.

Best regards,
Talent Acquisition Team
"""

    
    
    logger.info(f"[Worker {worker_id}] Accepted email & interview pack ready for {candidate_name}, batch_id: {batch_id}")
    draft_item = {
      "worker_id": worker_id,
      "batch_id": batch_id,
      "candidate_name": candidate_name,
      "candidate_email": candidate_email,
      "subject": subject,
      "body": body,
      "email_type": "accepted",
      "hr_accepted": False,
  }
    save_candidate_data(batch_id=batch_id,candidate_name=candidate_name,
                        candidate_email=candidate_email,subject=subject,
                        body=body,scan_summary=scan_summary,techincal_questions=techincal_questions,cv_text=cv_text,email_sent=False,is_accepted=is_accepted)
    logger.info("save candidate data is done")
    return {"subject": subject,"body":body,
            "pending_email":[draft_item]}


def build_reject_email(state: WorkerState) -> dict:
    worker_id = state["worker_id"]
    candidate_name = state["candidate_name"]
    candidate_email = state["candidate_email"]
    scan_summary = state["scan_summary"]
    batch_id=state["batch_id_data"]
    techincal_questions=state["techincal_questions"]
    cv_text=state["cv_data"]
    is_accepted=state["is_accepted"]


    subject=f"Application Update - {candidate_name}"
    body = f"""

Dear {candidate_name},

Thank you for taking the time to apply and share your CV with us. We truly appreciate your interest in joining our team.

After carefully reviewing your profile against the requirements for this role, we have decided not to move forward with your application at this stage. To help with your future applications, here is a brief summary of the key gaps we noticed relative to this specific position:
{scan_summary}

We encourage you to keep building on your current strengths and apply again for future openings that align closely with your experience. We wish you the very best in your job search and career ahead.

Best regards,
Talent Acquisition Team
"""



   
    logger.info(f"[Worker {worker_id}] Rejection email ready for {candidate_name}., batch_id: {batch_id}")
    draft_item = {
          "worker_id": worker_id,
          "batch_id": batch_id,
          "candidate_name": candidate_name,
          "candidate_email": candidate_email,
          "subject": subject,
          "body": body,
          "email_type": "rejected",
          "hr_accepted": False,
      }

    save_candidate_data(batch_id=batch_id,candidate_name=candidate_name,
                        candidate_email=candidate_email,subject=subject,
                        body=body,scan_summary=scan_summary,techincal_questions=techincal_questions,cv_text=cv_text,email_sent=False,is_accepted=is_accepted)
    logger.info("save candidate data is done")
    return {"body": body,"subject":subject,
                "pending_email":[draft_item]}


    
