from src.core.state import WorkerState
from src.core.logger import get_logger
from src.database.builder import save_candidate_data
logger = get_logger("EmailNodes")
from src.mcps.gmail_mcp import send_gmail_message

def send_email(state: WorkerState) -> dict:
    worker_id = state["worker_id"]
    candidate_name = state["candidate_name"]
    candidate_email = state["candidate_email"]
    scan_summary = state["scan_summary"]
    technical_questions = state["techincal_questions"]
    batch_id=state["batch_id_data"]
    cv_data=state["cv_data"]
    is_accepted= state["is_accepted"]
    email_draft=state["email_draft"]
    

    save_candidate_data(batch_id=batch_id,                  candidate_name=candidate_name,
    candidate_email=candidate_email,
    email_draft=email_draft,
    techincal_questions=technical_questions,
    cv_text=cv_data,
    is_accepted=is_accepted,scan_summary=scan_summary)

    send_gmail_message(to=candidate_email,subject=f"Subject: Interview Invitation – Technical Round | {candidate_name}",body=email_draft)

    logger.info(f"Email is send to {candidate_name}")



    
    


def rejection_email_node(state: WorkerState) -> dict:
    worker_id = state["worker_id"]
    candidate_name = state["candidate_name"]
    candidate_email = state["candidate_email"]
    scan_summary = state["scan_summary"]
    batch_id=state["batch_id_data"]
    cv_data=state["cv_data"]
    reject_email=state["rejection_email"]

    

    save_candidate_data(batch_id=batch_id,                  candidate_name=candidate_name,
        candidate_email=candidate_email,
        email_draft=reject_email,
        cv_text=cv_data,is_accepted=False,scan_summary=scan_summary,techincal_questions=[])

   
    send_gmail_message(to=candidate_email,subject=f"Subject: Application Update | {candidate_name}",body=reject_email)
    logger.info(f"Rejct email send to {candidate_name}")
    