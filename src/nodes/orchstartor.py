from src.core.state import overallstate
from src.core.logger import get_logger
from langgraph.types import Send


logger=get_logger("Orchstartor")

def orchstartor_node(state:overallstate)->list[Send]:
    try:
        logger.info("Orchstartor Starting...")
        job_description=state["job_description"]
        batch_id=state["batch_id"]
        logger.info(f"Job Description:{state["job_description"]},batch_id: {batch_id}")

        return [
            Send("process_cv",
            {
                "cv_data":item,
                "batch_id_data":batch_id,
                "worker_id": idx,
                "job_description_data": job_description,
                "itreations_num": 0,
            },
            )
        for idx,item in enumerate(state["cv"],start=1)
        ]
    
    except Exception as e:
        logger.error(f"Error in Orchstartor: {e}")
        raise e
