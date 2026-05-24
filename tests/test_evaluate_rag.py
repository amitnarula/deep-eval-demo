import os
import pytest
from backend.app.rag import evaluate_rag

def test_load_golden_dataset():
    dataset = evaluate_rag.load_golden_dataset(os.path.join(os.path.dirname(__file__), '../eval/golden_dataset.txt'))
    assert isinstance(dataset, list)
    assert len(dataset) > 0
    for item in dataset:
        assert 'question' in item and 'expected_answer' in item

def test_rag_pipeline():
    question = "What types of accounts are available?"
    answer = evaluate_rag.rag_pipeline(question)
    assert isinstance(answer, str)
    assert len(answer) > 0

def test_run_evaluation(tmp_path):
    # Patch report path to temp
    orig_save = evaluate_rag.HTMLReport.save
    def fake_save(self, path):
        fake_save.called = True
    fake_save.called = False
    evaluate_rag.HTMLReport.save = fake_save
    evaluate_rag.run_evaluation()
    assert fake_save.called
    evaluate_rag.HTMLReport.save = orig_save
