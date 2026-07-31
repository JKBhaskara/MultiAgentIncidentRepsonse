import unittest

from src.incident_response.graph import build_graph
from src.incident_response.main import run_demo


class IncidentWorkflowTests(unittest.TestCase):
    def test_run_demo_uses_graph_workflow_and_human_review(self) -> None:
        result = run_demo()
        self.assertEqual(result["graph_mode"], "langgraph")
        self.assertEqual(result["human_decision"], "approved")
        self.assertIn("triage", result["steps"])
        self.assertIn("communications", result["steps"])
        self.assertEqual(result["runtime_config"]["model_name"], "gpt-4o-mini")
        self.assertTrue(result["runtime_config"]["openai_api_key"])

    def test_build_graph_contains_expected_nodes(self) -> None:
        graph = build_graph()
        self.assertIn("triage", graph.nodes)
        self.assertIn("investigation", graph.nodes)
        self.assertIn("containment", graph.nodes)
        self.assertIn("human_review", graph.nodes)
        self.assertIn("communications", graph.nodes)


if __name__ == "__main__":
    unittest.main()
