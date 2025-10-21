# ProjectBasedHiringAgent

A Python-based agent for project-driven hiring workflows that orchestrates candidate intake, assessment, scoring, and follow-up workflows. This project uses LangGraph to model and run the hiring pipeline as a directed graph of nodes (data transforms, evaluation steps, notifications, etc.), enabling modular, auditable, and extensible hiring automation.

Quick summary
- Purpose: Automate project-based hiring workflows (take home projects, automated evaluation, scoring, notifications).
- Orchestration: Built using LangGraph to compose and run pipeline stages.
- Language: Python (100%).
- Status: Repository contains the Python code for the agent and supporting modules. See Issues for outstanding tasks and contributions.

Table of Contents
- Features
- Architecture & LangGraph overview
- Getting started
  - Requirements
  - Install
  - Configuration
  - Run locally
- Example LangGraph pipeline
- Testing
- Deployment notes
- Contributing
- Issues & how to pick a task
- Security & privacy
- License

Features
- Candidate intake and project assignment
- Automated evaluation runs (unit tests, code quality, style checks, timed tasks)
- Pluggable scoring and rubric engines
- Email / messaging notifications for candidates and reviewers
- Audit trail for decisions and reviewer annotations
- Extensible node-based pipeline via LangGraph

Architecture & LangGraph overview
The hiring workflow is modeled as a directed graph of nodes:
- Input nodes: receive candidate info, project submissions, or webhooks.
- Processing nodes: run tests, static analysis, plagiarism checks, or custom evaluation scripts.
- Scoring nodes: compute numeric and rubric-based scores.
- Output nodes: persist results, notify stakeholders, create tasks for reviewers.

LangGraph is used as the orchestration layer — each pipeline stage is represented as a node and connected through edges, making it easy to add, replace, or reorder steps. This provides observability and retry semantics for long-running steps.

Getting started

Requirements
- Python 3.8+
- git
- Optional: Docker (for containerized runs)
- Access to an SMTP provider (or other notification channel) if you use email notifications

Install
1. Clone the repo:
```bash
git clone https://github.com/21J41A0449/ProjectBasedHiringAgent.git
cd ProjectBasedHiringAgent
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate      # Windows (PowerShell/CMD)
```

3. Install dependencies (adjust to the repository's requirements file):
```bash
pip install -r requirements.txt
# ensure LangGraph is installed; if it's a pip package:
pip install langgraph
```

Configuration
- Copy environment variables template and update:
```bash
cp .env.example .env
# edit .env to add provider keys, SMTP credentials, database URL, etc.
```
- Typical env vars:
  - DATABASE_URL (for results/metadata)
  - SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS
  - LANGGRAPH_BACKEND (if LangGraph requires a backend setting)
  - SECRET_KEY or other API keys as needed

Run locally
- Example (if repository includes a main runner script):
```bash
python run_agent.py            # starts agent and listens for submissions
# or
python -m project_agent.main   # module-style run
```
- For development, you may run individual pipeline scripts or test harnesses that simulate candidate submissions.

Example LangGraph pipeline
Below is a minimal illustrative example showing how a LangGraph pipeline could be defined in Python. Adapt to the actual LangGraph API used in your project.

```python
# example_pipeline.py
from langgraph import Graph, Node  # adjust imports to your LangGraph package

# Node implementations (pseudo-code)
class IngestCandidate(Node):
    def run(self, payload):
        # normalize, validate and store candidate info
        return {"candidate_id": payload["id"], "submission_path": payload["path"]}

class RunTests(Node):
    def run(self, ctx):
        # run unit tests or evaluation suite against the submission
        result = run_candidate_tests(ctx["submission_path"])
        return {"test_results": result, "passed": result["passed"]}

class Score(Node):
    def run(self, ctx):
        # compute score from results, static analysis, time taken, etc.
        score = compute_score(ctx["test_results"])
        return {"score": score}

class Notify(Node):
    def run(self, ctx):
        # send email or slack notification using configured provider
        notify_recruiter_and_candidate(ctx["candidate_id"], ctx["score"])
        return {"notified": True}

# Build and run graph
g = Graph("hiring-pipeline")
g.add_node("ingest", IngestCandidate())
g.add_node("tests", RunTests())
g.add_node("score", Score())
g.add_node("notify", Notify())

g.add_edge("ingest", "tests")
g.add_edge("tests", "score")
g.add_edge("score", "notify")

if __name__ == "__main__":
    # Example payload could come from an API endpoint or a CLI test fixture
    payload = {"id": "cand123", "path": "/tmp/submissions/cand123"}
    g.execute(payload)
```

Adjust the code above to match the LangGraph constructs used in this project (node classes, execution API, persistence/backends).

Testing
- Unit tests: run with pytest
```bash
pytest tests
```
- Integration / pipeline tests: run sample candidate flows (see tests/integration or scripts/test_flow.py if present).
- Add CI to run tests on PRs (GitHub Actions recommended).

Deployment notes
- For production, run the agent as a long-lived service or job scheduler with process supervision (systemd, Docker + container orchestrator).
- Use persistent storage for graph state and results (Postgres, Redis, or whatever LangGraph backend you use).
- Secure API endpoints and secrets (use Vault or secrets manager in production).

Contributing
Thank you for contributing! The project currently has open issues and needs help with bug fixes, tests, documentation, and features.

How to contribute
1. Check Issues to find tasks (look for labels: good first issue, help wanted).
2. Comment on the issue to claim it.
3. Create a topic branch:
```bash
git checkout -b fix/<issue-number>-short-desc
```
4. Make changes, add tests, and run the test suite.
5. Commit and push your branch, then open a PR referencing the issue (e.g., Fixes #123).

Contributor guidelines
- Follow the project's code style and lint rules.
- Write tests for new logic or bug fixes.
- Add clear commit messages and PR descriptions.
- For large changes, open an issue first to discuss the design.

Issues & how to pick a task
- Start with issues labeled "good first issue" or "documentation".
- If no labeled issues exist, try running tests locally and open issues for failing or brittle tests you encounter.
- If you want, paste the list of issues here and I can help you prioritize and propose starter tasks.

Security & privacy
- This project may process candidate personal data. Do not store or transmit PII without proper encryption and compliance.
- Do not upload real candidate submissions or personal data to public issue trackers.
- For security vulnerabilities, contact the repository owner directly (do not open a public issue).

License
- Add a LICENSE file if not present. MIT is a common permissive choice:
  - See LICENSE or create one at the repo root.

Acknowledgements
- LangGraph (or your chosen orchestration framework) for pipeline modeling.

Contact / Maintainers
- Repo owner: @21J41A0449
- For questions or help, open an issue or reach out via GitHub.

