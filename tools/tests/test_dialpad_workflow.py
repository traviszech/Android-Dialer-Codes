#!/usr/bin/env python3
import importlib.util
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from types import SimpleNamespace

spec = importlib.util.spec_from_file_location("dialpad", Path(__file__).resolve().parents[1] / "test_dialpad.py")
dialpad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dialpad)


def result(code, observation):
    return {"code": code, "observation": observation}


class WorkflowTests(unittest.TestCase):
    def test_y_advances_without_extra_prompt_and_preserves_report(self):
        with tempfile.TemporaryDirectory() as path:
            report = Path(path) / "result.json"
            args = SimpleNamespace(workflow=True, report=report)
            with patch.object(dialpad, "run_one_test", side_effect=[
                result("*#06#", "triggered"), result("*#9999#", "triggered")
            ]) as run, patch("builtins.input") as prompt:
                results = dialpad.run_workflow(None, args, dialpad.WORKFLOW, "oem", "0")
                self.assertEqual([c.args[2] for c in run.call_args_list], ["*#06#", "*#9999#"])
                self.assertEqual(run.call_args_list[0].args[-1], "*#9999#")
                self.assertIsNone(run.call_args_list[1].args[-1])
                prompt.assert_not_called()
                self.assertEqual(json.loads(report.read_text())["results"], results)

    def test_n_or_unsure_stops_without_confirmation(self):
        for observation in ("not_triggered", "unknown"):
            with self.subTest(observation=observation):
                args = SimpleNamespace(workflow=True, report=None)
                with patch.object(dialpad, "run_one_test", return_value=result("*#06#", observation)) as run, \
                     patch("builtins.input", return_value="stop") as prompt:
                    results = dialpad.run_workflow(None, args, dialpad.WORKFLOW, "oem", "0")
                    self.assertEqual(len(results), 1)
                    prompt.assert_called_once()
                    run.assert_called_once()

    def test_n_continues_only_after_clear_confirmation(self):
        args = SimpleNamespace(workflow=True, report=None)
        with patch.object(dialpad, "run_one_test", side_effect=[
            result("*#06#", "not_triggered"), result("*#9999#", "triggered")
        ]) as run, patch("builtins.input", return_value="test") as prompt:
            results = dialpad.run_workflow(None, args, dialpad.WORKFLOW, "oem", "0")
            self.assertEqual(len(results), 2)
            self.assertEqual(run.call_count, 2)
            prompt.assert_called_once()

    def test_second_failure_keeps_first_result(self):
        with tempfile.TemporaryDirectory() as path:
            report = Path(path) / "result.json"
            args = SimpleNamespace(workflow=True, report=report)
            with patch.object(dialpad, "run_one_test", side_effect=[
                result("*#06#", "triggered"), RuntimeError("keypad not ready")
            ]):
                with self.assertRaises(RuntimeError):
                    dialpad.run_workflow(None, args, dialpad.WORKFLOW, "oem", "0")
                self.assertEqual(len(json.loads(report.read_text())["results"]), 1)

    def test_fixed_workflow_and_samsung_only(self):
        self.assertEqual(dialpad.WORKFLOW, ("*#06#", "*#9999#"))
        self.assertEqual(dialpad.APPROVED["*#9999#"][1], "samsung")


if __name__ == "__main__":
    unittest.main()
