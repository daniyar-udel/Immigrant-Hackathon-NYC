# InvestorBridge AI

InvestorBridge AI is an AI pitch room for immigrant technical founders. It helps founders validate their startup idea, sharpen positioning, build an investor-ready narrative, simulate a live investor pitch, and improve through AI feedback.

## Run locally

Backend:

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --port 8000
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

## Demo Flow

1. Validate the startup idea and founder-market fit.
2. Sharpen ICP, problem statement, wedge, why now, and business model.
3. Build an investor-ready deck narrative with slide-by-slide notes.
4. Simulate a live pitch with screen share, camera, microphone, transcript, and investor Q&A.
5. Generate the final Investor Readiness Report and improvement roadmap.

## Agentic Layer

The backend uses a LangGraph `StateGraph` orchestration layer:

```text
local_market_rag
  -> validate_agent
  -> sharpen_agent
  -> build_agent
  -> simulate_agent
  -> improve_agent
```

Tools:

- `local_market_rag`: retrieves curated market evidence for the founder's idea.
- `baseten_deepseek_llm`: rewrites investor Q&A answers through Baseten Model APIs using `deepseek-ai/DeepSeek-V3.1`.
- deterministic fallback: keeps the demo reliable when no API key is configured.
