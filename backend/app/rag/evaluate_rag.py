import os
from deepeval import evaluate
from deepeval.metrics import FaithfulnessMetric, AnswerRelevancyMetric
from deepeval.report import HTMLReport

# Configurable metrics
def get_metrics():
    return [
        FaithfulnessMetric(),
        AnswerRelevancyMetric(),
    ]

def load_golden_dataset(path):
    data = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            if '|' in line:
                q, a = line.strip().split('|', 1)
                data.append({'question': q, 'expected_answer': a})
    return data

from backend.app.rag.retrieval import rag_retrieval
def rag_pipeline(question):
    context = rag_retrieval.get_context(question)
    # Here you would call your LLM with the context and question. For now, just return the context as a placeholder.
    return context

def run_evaluation():
    dataset = load_golden_dataset(os.path.join(os.path.dirname(__file__), '../eval/golden_dataset.txt'))
    metrics = get_metrics()
    results = []
    for item in dataset:
        answer = rag_pipeline(item['question'])
        result = evaluate(
            generated_output=answer,
            expected_output=item['expected_answer'],
            metrics=metrics,
            input=item['question']
        )
        results.append(result)
    report = HTMLReport(results)
    report.save(os.path.join(os.path.dirname(__file__), '../eval/eval_report.html'))
    print("Evaluation complete. Report saved to eval/eval_report.html.")

if __name__ == "__main__":
    run_evaluation()
