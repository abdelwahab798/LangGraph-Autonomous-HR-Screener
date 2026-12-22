from src.core.state import Overallstate
from src.core.logger import get_logger
from langgraph.types import interrupt
from src.mcps.gmail_mcp import send_gmail_message
from src.database.builder import update_candidate_data

logger = get_logger("EmailNodes")

def send_email(state:Overallstate) -> dict:
    pending_emails=state["pending_emails"]
    reviewed_items=interrupt(pending_emails)

    if isinstance(reviewed_items,dict):
        reviewed_items= [reviewed_items]

    worker_findings=[]
    for item in reviewed_items:
        batch_id=item["batch_id"]
        candidate_name=item["candidate_name"]
        candidate_email=item["candidate_email"]
        subject=item["subject"]
        body=item["body"]
        email_type=item["email_type"]
        hr_accepted=item["hr_accepted"]

        metadata=send_gmail_message(to=candidate_email,subject=subject,body=body)
        email_sent=metadata["email_sent"]
        
        update_candidate_data(batch_id=batch_id,candidate_email=candidate_email,subject=subject,body=body,hr_decision=True,email_sent=email_sent)

        worker_findings.append({
        "worker_id": item.get("worker_id"),
        "batch_id": batch_id,
        "candidate_name": item.get("candidate_name", ""),
        "candidate_email": candidate_email,
        "email_type": item.get("email_type"),
        "hr_decision": True,
        "email_sent": True,
        "subject": subject,
        "body": body,
    })

    return {"worker_findings": worker_findings}


        

   






    
    
    
        


   

    

    

    



    
    


