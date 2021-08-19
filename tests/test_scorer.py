import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from property_scorer import PropertyScorer

def test_criteria_io(tmp_path):
    criteria_file = tmp_path / "criteria.json"
    import os
    os.environ["OPENAI_API_KEY"] = "mock-key"
    
    scorer = PropertyScorer(criteria_file)
    assert criteria_file.exists()
    assert scorer.criteria["max_hoa"] == 150.0
