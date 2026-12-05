from src.core.logger import get_logger
from src.core.state import WorkerState
from ulits.helpers import get_structred_llm
from src.core.schema import EvaluatorSchema

logger=get_logger("Evaluator")
structerd_llm=get_structred_llm("openrouter/free",EvaluatorSchema)
logger.info("Structred llm iniliaze done")


def evaluator_node(state:WorkerState)->dict:
    try:
        job_description=state["job_description_data"]
        cv=state["cv_data"]
        techincal_q=state["techincal_questions"]
        itreation=state["itreations_num"]

        prompt=f""" You are a Senior Technical Interview Lead acting as a Quality Assurance Evaluator for INTERVIEW QUESTIONS.

IMPORTANT RULE:
- Do NOT evaluate the candidate. The candidate has ALREADY been screened and accepted.
- Your ONLY job is to evaluate the quality of the GENERATED TECHNICAL QUESTIONS below against the Job Description and Candidate CV.

Evaluation Criteria for the Questions:
1. Specificity: Do the questions directly reference the candidate's actual projects, tools, and claims from their CV instead of generic textbook definitions?
2. JD Alignment: Do they cover the core technical requirements in the Job Description?
3. Depth & Probe Quality: Do they test architectural trade-offs, debugging, edge cases, and real understanding (not just "What is X?")?
4. Actionable Feedback: If score < 7, list exact improvements in 'weaknesses' so the Generator can rewrite better questions.

Job Description:{job_description}

Candidate CV (reference context only):{cv}

Generated Technical Questions to Evaluate:
{techincal_q}"""

        response=structerd_llm.invoke(prompt)
        logger.info(f"Eval_overall_score: {response.overall_score}|Eval_summary: {response.eval_summary} |  Strengths: {response.strengths} | Weaknesses: {response.weaknesses} ")
        itreation=itreation+1
        return{
            "eval_overall_score":response.overall_score,
            "eval_summary":response.eval_summary,
            "strengths":response.strengths,
            "weaknesses":response.weaknesses,
            "itreations_num":itreation
        }
    except Exception as e:
        logger.error("we have error in genrator: ",e)
        raise e


