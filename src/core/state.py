from typing import TypedDict, List, Annotated
from operator import add

from sqlalchemy import Boolean

class overallstate(TypedDict):
    job_description: str
    cv:list[dict]
    batch_id: str
    worker_findings: Annotated[List[dict], add]
    pending_email:Annotated[List[dict], add]
    sent_emails: Annotated[List[dict], add]
    hr_accepted: Boolean
    
    


class WorkerState(TypedDict):

# Orchstartor Input
    cv_data:str
    worker_id: int
    job_description_data: str

# candiate data
    candidate_name:str
    candidate_email:str
    scan_summary:str
    itreations_num : int
    is_accepted: bool

# Email
    subject:str
    body:str

# optimize
    eval_overall_score:int
    strengths:list[str]
    weaknesses:list[str]


# if accepted
    eval_summary:str
    techincal_questions:list[str]


# Bridge back to OverallState
    worker_findings: Annotated[List[dict], add]
    batch_id_data:str
   


