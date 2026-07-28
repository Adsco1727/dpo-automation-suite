from .errors import AutomationError


def validate_automation_payload(payload: dict):
    if "task_id" not in payload:
        raise AutomationError("Missing task_id")
    if "action" not in payload:
        raise AutomationError("Missing action")
    return True
