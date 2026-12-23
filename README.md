# Autonomous Coding Agent with Browser-Based Execution

An AI-powered Python coding agent built using **Ollama, FastAPI, Python, and Pyodide**. It generates Python code from natural-language instructions, executes it in a browser-based Python runtime, captures execution errors, and supports iterative code correction with a maximum of three attempts.

## Application Demo

The following screenshot demonstrates successful code generation,
browser-based execution, and error recovery.

![Autonomous Coding Agent Recovery Demo](screenshots/recovery-demo.webp)

## Features

- Local LLM integration using Ollama (`llama3.2:1b`).
- Natural-language to Python code generation.
- Browser-based Python execution using Pyodide Web Workers.
- Execution output and error capture.
- Iterative error feedback and code correction.
- Maximum three execution attempts.
- Execution timeout.
- Benchmark evaluation using predefined coding tasks.
- JSON-based result storage.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend and agent logic |
| Ollama | Local LLM integration |
| Llama 3.2 1B | Code generation |
| FastAPI | Backend API |
| Pyodide | Browser-based Python runtime |
| JavaScript | Frontend and worker communication |
| HTML/CSS | User interface |
| Pytest | Automated testing |

## Architecture

1. User submits a coding task through the browser interface.
2. FastAPI forwards the task to the coding agent.
3. Ollama generates Python code.
4. The generated code is sent to a browser Web Worker.
5. Pyodide executes the code and returns its output or error.
6. If execution fails, the error is sent back to the agent for correction.
7. The process stops after successful execution or a maximum of three attempts.

## Benchmark Results

The initial benchmark used 10 predefined Python programming tasks.

| Metric | Result |
|---|---:|
| Total tasks | 10 |
| Code generated | 10 |
| Generation failures | 0 |
| Code generation rate | 100% |

All 10 tasks successfully produced generated Python code on the first attempt.

**Note:** These results measure code generation, not successful execution of all 10 benchmark programs. Execution accuracy and recovery rate require separate evaluation.

## Automated Testing

| Metric | Result |
|---|---:|
| Automated tests | 4 |
| Tests passed | 4 |
| Tests failed | 0 |

Test coverage includes:
- Python code generation.
- Error feedback to the model.
- Rejection of invalid model responses.
- Ollama connection error handling.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/paridhi-gif/-autonomous-coding-agent.git
cd -autonomous-coding-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and start Ollama

Download Ollama from https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:1b
```

### 6. Start the application

```bash
uvicorn app:app --reload
```

Open the application at:

```text
http://127.0.0.1:8000
```

## Testing

Run the automated tests:

```bash
pytest -v
```

## Execution and Security Limitations

Python execution takes place in a browser-based Pyodide Web Worker rather than a dedicated operating-system sandbox.

The worker can be terminated after a timeout, but this setup is not equivalent to Docker or a hardened isolated execution environment. It should not be used to execute untrusted code in a production environment.

## Future Improvements

- Larger benchmark dataset.
- Automated recovery-rate evaluation.
- Stronger execution isolation.
- Memory and CPU resource controls.
- Detailed execution logs and performance metrics.
- Improved code validation and safety checks.

## Author

Developed as an AI engineering project demonstrating local LLM integration, code generation, execution feedback, and iterative error correction.

**GitHub Repository:** https://github.com/paridhi-gif/-autonomous-coding-agent