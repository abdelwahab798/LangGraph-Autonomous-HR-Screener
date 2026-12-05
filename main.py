from pathlib import Path
from ulits.Reader import load_cvs_from_folder
from src.graph.workflow import graph  
from src.core.logger import get_logger
from src.database.builder import save_hr_data
from ulits.helpers import init_db

logger = get_logger("MainTest")

def run_test():
    cvs_folder = Path("data/sample_cvs")
    cvs_list = load_cvs_from_folder(cvs_folder)

    if not cvs_list:
        logger.error("No CVs found in data/sample_cvs! Please add at least 1 PDF.")
        return

    sample_jd = """
    Role: Junior AI / Machine Learning Engineer
    Requirements:
    - Strong proficiency in Python, PyTorch or TensorFlow, and Scikit-learn.
    - Hands-on experience building NLP, RAG, or LLM-based applications (LangChain, LangGraph, Hugging Face).
    - Experience deploying ML models via FastAPI and Docker.
    - Familiarity with SQL or vector databases (Qdrant, FAISS).
    """
    init_db()
    batch_id="a1"
    save_hr_data(batch_id,"a1",sample_jd)

    

    initial_state = {
        "job_description": sample_jd,
        "cv": cvs_list,
        "worker_findings": [],
        "batch_id":batch_id
    }

    logger.info(f"Starting LangGraph workflow for {len(cvs_list)} CVs...for batch_id: {batch_id}")

    final_state = graph.invoke(initial_state)

    print("\n" + "=" * 60)
    print("FINAL WORKER FINDINGS")
    print("=" * 60)

    findings = final_state.get("worker_findings", [])
    for item in findings:
        print(f"\n[Worker {item.get('worker_id')}] Candidate: {item.get('candidate_name')} ({item.get('candidate_email')})")
        print(f"Accepted: {item.get('is_accepted')}")
        print(f"Summary: {item.get('scan_summary')}")
        
        if item.get("technical_questions"):
            print("\nGenerated Technical Questions:")
            for i, q in enumerate(item["technical_questions"], 1):
                print(f"  {i}. {q}")
                
        print("\nEmail Draft:")
        print(item.get("email_draft"))
        print("-" * 60)

if __name__ == "__main__":
    run_test()