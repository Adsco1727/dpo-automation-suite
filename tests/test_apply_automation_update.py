def test_can_apply_automation_update_deterministically():
    written = []

    def fake_writer(sheet, payload):
        written.append((sheet, payload))

    class FakeLedgerApi:
        def read_rows(self, sheet):
            return []

    from dpo_automation_suite.automation_ops import AutomationOps

    api = FakeLedgerApi()
    ops = AutomationOps(api, fake_writer)

    payload = {"task_id": "T123", "action": "run"}
    assert ops.apply_automation_update(payload) is True
    assert written[0][0] == "AUTOMATION_QUEUE"
