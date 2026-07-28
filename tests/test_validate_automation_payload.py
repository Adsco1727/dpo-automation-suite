import pytest
from dpo_automation_suite.payloads import validate_automation_payload


def test_valid_automation_payload():
    assert validate_automation_payload({"task_id": "T123", "action": "run"}) is True


def test_missing_fields_fail():
    with pytest.raises(Exception):
        validate_automation_payload({"task_id": "T123"})
