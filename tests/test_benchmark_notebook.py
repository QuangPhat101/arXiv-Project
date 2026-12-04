"""Offline notebook checks for milestone1_benchmark.ipynb.

Validates notebook structure, CANDIDATE_DIRS and Plotly setup, compilation of
all code cells, absence of crawler/path leakage, pre-executed visualization
outputs, and 1:1 synchronization with the sibling arXiv-Report repository.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks/milestone1_benchmark.ipynb"
EXPECTED_CELL_COUNT = 27


def load_notebook():
    if not NOTEBOOK.exists():
        raise FileNotFoundError(f"Notebook not found: {NOTEBOOK}")
    return json.loads(NOTEBOOK.read_text(encoding="utf-8"))


class BenchmarkNotebookTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nb = load_notebook()
        cls.cells = cls.nb.get("cells", [])

    def test_notebook_exists_and_format(self):
        self.assertTrue(NOTEBOOK.is_file())
        self.assertEqual(self.nb.get("nbformat"), 4)
        self.assertEqual(len(self.cells), EXPECTED_CELL_COUNT)

    def test_compile_all_code_cells(self):
        for i, cell in enumerate(self.cells):
            if cell.get("cell_type") == "code":
                source = "".join(cell.get("source", []))
                compile(source, f"milestone1_benchmark_cell_{i + 1}", "exec")

    def test_uses_candidate_dirs_and_plotly_config(self):
        setup_source = "".join(self.cells[2].get("source", []))
        self.assertIn("CANDIDATE_DIRS", setup_source)
        self.assertIn("pio.renderers.default", setup_source)

    def test_no_forbidden_patterns(self):
        for i, cell in enumerate(self.cells):
            source = "".join(cell.get("source", []))
            self.assertFalse(
                re.search(r"^\s*(from|import)\s+src\b", source, re.MULTILINE),
                f"Cell {i + 1} imports from src/",
            )
            self.assertNotIn("/home/domi1712", source, f"Cell {i + 1} has hardcoded absolute path")
            self.assertNotIn("/Users/", source, f"Cell {i + 1} has hardcoded absolute path")

    def test_pre_executed_outputs_present(self):
        required_output_cells = [7, 9, 11, 13, 16, 17, 19, 21, 25]
        for idx in required_output_cells:
            outputs = self.cells[idx].get("outputs", [])
            self.assertGreater(len(outputs), 0, f"Cell {idx} has no pre-executed output")
            for out in outputs:
                self.assertNotEqual(out.get("output_type"), "error", f"Cell {idx} has error output: {out}")

        for idx in [11, 17, 21]:
            has_png = any("image/png" in out.get("data", {}) for out in self.cells[idx].get("outputs", []))
            self.assertTrue(has_png, f"Cell {idx} must contain image/png output")

        for idx in [19, 25]:
            plotly_outputs = [
                out["data"]["application/vnd.plotly.v1+json"]
                for out in self.cells[idx].get("outputs", [])
                if "application/vnd.plotly.v1+json" in out.get("data", {})
            ]
            self.assertGreater(len(plotly_outputs), 0, f"Cell {idx} must contain Plotly MIME output")
            for payload in plotly_outputs:
                self.assertNotIn('"bdata"', json.dumps(payload), f"Cell {idx} Plotly output must not use bdata")

    def test_sibling_report_sync(self):
        candidates = [
            ROOT.parent / "arXiv-Report/milestone1/performance.ipynb",
            ROOT.parent / "report/milestone1/performance.ipynb",
        ]
        report_nb = next((p for p in candidates if p.is_file()), None)
        if report_nb is None:
            self.skipTest("arXiv-Report sibling repository not found")
        data = json.loads(report_nb.read_text(encoding="utf-8"))
        self.assertEqual(len(data.get("cells", [])), len(self.cells))
        for i, (rep_cell, proj_cell) in enumerate(zip(data["cells"], self.cells)):
            self.assertEqual(
                rep_cell.get("cell_type"),
                proj_cell.get("cell_type"),
                f"Mismatch in cell {i} type between report and project notebooks",
            )
            self.assertEqual(
                "".join(rep_cell.get("source", [])),
                "".join(proj_cell.get("source", [])),
                f"Mismatch in cell {i} source between report and project notebooks",
            )


if __name__ == "__main__":
    unittest.main()
