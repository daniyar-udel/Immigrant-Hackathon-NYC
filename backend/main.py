from __future__ import annotations

from typing import Any

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .agents import PitchBridgeGraph


app = FastAPI(title="InvestorBridge AI", version="0.2.0")
graph = PitchBridgeGraph()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    stage: str = "problem"
    context: str = ""


class FinalReportRequest(BaseModel):
    deck_text: str = ""
    startup_brief: str = ""
    transcript: str = ""
    metrics: dict[str, Any] = Field(default_factory=dict)
    qna: list[dict[str, str]] = Field(default_factory=list)


class SessionRunRequest(BaseModel):
    startup_idea: str = ""
    target_customer: str = ""
    problem: str = ""
    current_solution: str = ""
    founder_background: str = ""
    stage: str = "idea"
    transcript: str = ""
    metrics: dict[str, Any] = Field(default_factory=dict)
    qna: list[dict[str, str]] = Field(default_factory=list)


class MLPredictRequest(BaseModel):
    session_state: dict[str, Any] = Field(default_factory=dict)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "product": "InvestorBridge AI"}


@app.post("/api/session/run")
def run_session(request: SessionRunRequest) -> dict[str, Any]:
    return graph.run_session(request.model_dump())

@app.post("/api/analyze-deck")
async def analyze_deck(
    startup_brief: str = Form(""),
    deck_text: str = Form(""),
    file: UploadFile | None = File(None),
) -> dict[str, Any]:
    uploaded_text = ""
    file_meta: dict[str, Any] | None = None
    if file:
        raw = await file.read()
        file_meta = {"filename": file.filename, "content_type": file.content_type, "bytes": len(raw)}
        if (file.content_type or "").startswith("text/") or (file.filename or "").lower().endswith((".txt", ".md")):
            uploaded_text = raw.decode("utf-8", errors="ignore")

    text = "\n".join(part for part in [startup_brief, deck_text, uploaded_text] if part.strip())
    if not text.strip():
        text = "InvestorBridge AI helps immigrant technical founders become investor-ready through live pitch simulation, deck analysis, delivery coaching, and investor Q&A."

    result = graph.analyze_deck(text)
    result["file"] = file_meta
    return result


@app.post("/api/investor-question")
def investor_question(request: QuestionRequest) -> dict[str, str]:
    return graph.investor_question(request.stage, request.context)


@app.post("/api/ml/predict-readiness")
def predict_readiness(request: MLPredictRequest) -> dict[str, Any]:
    return {"ml_prediction": graph.predict_readiness(request.session_state)}


@app.post("/api/final-report")
def final_report(request: FinalReportRequest) -> dict[str, Any]:
    return graph.final_report(request.model_dump())
