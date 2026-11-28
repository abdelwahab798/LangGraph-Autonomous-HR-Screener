from src.core.state import WorkerState
from src.core.logger import get_logger

logger = get_logger("Routers")

def route_after_scanner(state: WorkerState) -> str:
    try:
        worker_id = state["worker_id"]
        if state["is_accepted"]:
            logger.info(f"[Worker {worker_id}] Accepted -> Routing to Generator")
            return "generator"
        else:
            logger.info(f"[Worker {worker_id}] Rejected -> Routing to Rejection Email")
            return "rejection"
    except Exception as e:
        logger.error(f"we have error in route_after_scanner: {e}")
        raise e


def route_after_evaluator(state: WorkerState) -> str:
    try:
        worker_id = state["worker_id"]
        score = state["eval_overall_score"]      
        iterations = state["itreations_num"]     

        if score >= 7 or iterations >= 3:
            logger.info(f"[Worker {worker_id}] Questions Approved (Score: {score}, Iter: {iterations}) -> Routing to Accepted Email")
            return "accepted_email"
        else:
            logger.info(f"[Worker {worker_id}] Score too low ({score}) -> Looping back to Generator")
            return "generator"
    except Exception as e:
        logger.error(f"we have error in route_after_evalutor: {e}")
        raise e