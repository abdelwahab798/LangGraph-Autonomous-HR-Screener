from langgraph.types import interrupt
from src.core.logger import get_logger
from src.core.state import overallstate
from src.database.builder import update_candidate_data

logger = get_logger("Sender_Node")


def send_email_via_mcp(to_email: str, subject: str, body: str) -> None:
  # اربط هنا نداء Gmail MCP الفعلي عندك
  logger.info(f"Sending email via Gmail MCP to {to_email} | Subject: {subject}")


def sender_node(state: overallstate) -> dict:
  pending_emails = state.get("pending_email", [])

  # 1. وقف الـ Graph وعرض المسودات للـ HR
  reviewed_items = interrupt(pending_emails)

  # في حال رجع عنصر واحد كـ dict بدل list نحوله لقائمة بأمان
  if isinstance(reviewed_items, dict):
    reviewed_items = [reviewed_items]

  worker_findings = []

  for item in reviewed_items:
    batch_id = item["batch_id"]
    candidate_email = item["candidate_email"]
    candidate_name = item.get("candidate_name", "")
    worker_id = item.get("worker_id")
    subject = item["subject"]
    body = item["body"]
    hr_accepted = bool(item.get("hr_accepted", False))

    if hr_accepted:
      send_email_via_mcp(
          to_email=candidate_email,
          subject=subject,
          body=body,
      )

      # 3. تحديث السجل الموجود في الداتابيز
      update_candidate_data(
          batch_id=batch_id,
          candidate_email=candidate_email,
          subject=subject,
          body=body,
          hr_decision=True,
          email_sent=True,
      )
      email_status = True
    else:
      # تحديث قرار الـ HR وحفظ أي تعديل حصل في المسودة حتى لو لم يُرسل الإيميل
      update_candidate_data(
          batch_id=batch_id,
          candidate_email=candidate_email,
          subject=subject,
          body=body,
          hr_decision=False,
          email_sent=False,
      )
      email_status = "skipped"

    worker_findings.append({
        "worker_id": worker_id,
        "batch_id": batch_id,
        "candidate_name": candidate_name,
        "candidate_email": candidate_email,
        "email_type": item.get("email_type"),
        "hr_accepted": hr_accepted,
        "email_sent": hr_accepted,
        "email_status": email_status,
        "subject": subject,
        "body": body,
    })

  logger.info(
      f"Sender node finished processing {len(worker_findings)} candidates"
  )
  return {"worker_findings": worker_findings}