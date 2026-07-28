def test_can_read_automation_tasks():
    from dpo_automation_suite.automation_ops import AutomationOps

    class FakeLedgerApi:
        def read_rows(self, sheet):
            assert sheet == "INGESTION_QUEUE"
            return [{"batch_id": "T123", "ingestion_type": "run", "status": "pending", "source_repo": "x"}]

    api = FakeLedgerApi()
    ops = AutomationOps(api, None)

    rows = ops.read_automation_tasks()
    assert rows[0]["task_id"] == "T123"
