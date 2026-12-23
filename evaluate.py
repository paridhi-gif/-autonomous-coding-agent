
import json
from pathlib import Path

from agent import generate_code

BASE_DIR = Path(__file__).resolve().parent
TASKS_FILE = BASE_DIR / "tasks.json"
RESULTS_FILE = BASE_DIR / "results.json"


def evaluate():
    tasks = json.loads(TASKS_FILE.read_text(encoding="utf-8"))

    results = []

    for item in tasks:
        print(f"\nTask {item['id']}: {item['task']}")

        try:
            code = generate_code(item["task"])

            result = {
                "id": item["id"],
                "task": item["task"],
                "category": item["category"],
                "generated_code": code,
                "expected_output": item["expected_output"],
                "status": "generated",
                "attempts": 1
            }

            print("Code generated successfully.")

        except Exception as exc:
            result = {
                "id": item["id"],
                "task": item["task"],
                "category": item["category"],
                "expected_output": item["expected_output"],
                "status": "generation_failed",
                "error": str(exc),
                "attempts": 0
            }

            print(f"Generation failed: {exc}")

        results.append(result)

    RESULTS_FILE.write_text(
        json.dumps(results, indent=4),
        encoding="utf-8"
    )

    successful = sum(
        item["status"] == "generated" for item in results
    )

    print("\n========== EVALUATION SUMMARY ==========")
    print(f"Total tasks: {len(tasks)}")
    print(f"Code generated: {successful}")
    print(f"Generation failures: {len(tasks) - successful}")
    print(f"Generation rate: {successful / len(tasks) * 100:.1f}%")
    print(f"Results saved to: {RESULTS_FILE}")


if __name__ == "__main__":
    evaluate()
