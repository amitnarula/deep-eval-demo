from fastapi import APIRouter
import subprocess
import os

router = APIRouter()

@router.post("/run-eval")
def run_eval():
    eval_script = os.path.join(os.path.dirname(__file__), "app", "rag", "evaluate_rag.py")
    result = subprocess.run(["python", eval_script], capture_output=True, text=True)
    if result.returncode != 0:
        return {"status": "error", "output": result.stderr}
    return {"status": "ok", "output": result.stdout}
