# Policy RAG — evidence-first policy assistant

Synthetic financial-services policy knowledge assistant with BM25-style lexical retrieval, an extractive baseline, optional LLM generation, citations, abstention, an evaluation harness, and token/latency metrics. No real financial or customer records are included. This is not legal/compliance advice.

## Discovery & specification
A compliance operations manager wants faster policy lookup without inventing answers. Current workflow: employee asks question → analyst searches manuals → verifies rule → responds or escalates. Keep document owners accountable for the authoritative policy. First clarify access controls, document versions, stale sources, audit needs and cost of an incorrect answer. Success metrics: analyst handling time, retrieval recall, supported-answer rate and escalation accuracy.

```mermaid
flowchart LR
  Q[Question] --> R[BM25 retrieval]
  D[Policy excerpts] --> R
  R --> G{Evidence threshold}
  G -->|low| X[Abstain]
  G -->|high| A[Extract or generate]
  A --> C[Citation ID validation]
  C --> O[Answer or abstain]
```

## Run (Python 3.11+, no dependencies for offline mode)
```bash
python -m unittest discover -v
python rag.py "When are travel receipts due?"
python rag.py "What is the cafeteria menu?"
python evaluate.py --out eval-report.json
```
Live generation is optional: `pip install -r requirements-live.txt`, set `OPENAI_API_KEY` and `OPENAI_MODEL` to a model supporting JSON output, then run `python rag.py "When are travel receipts due?" --live` or `python evaluate.py --live`. The live path transmits synthetic question/evidence to the provider; never substitute private documents without approval. Live inference was not tested here.

## ADR-001 — start with lexical retrieval
For a small, structured corpus and explainable policy IDs, use a lexical index before adopting a vector database. This makes ranking and evaluation reproducible. The extractive baseline returns the best passage, while the optional LLM can synthesize from retrieved passages. Low retrieval scores, malformed responses or citations outside the retrieved set trigger abstention. Citation membership does NOT establish semantic entailment; model answers still need evaluation and expert review. The retrieval threshold is a demonstration heuristic, not calibrated confidence.

## Evaluation & delivery
The eight synthetic cases check expected source retrieval, key answer phrases and out-of-domain abstention. `evaluate.py` reports recall@3, pass count, abstention accuracy, token totals and median latency. These cases are not a held-out benchmark; expand to paraphrases, conflicting policy versions, injection attacks and expert-rated answers before deployment. The CI workflow runs unit tests and the offline evaluation gate. Docker runs the offline example.

**Production gaps:** authenticated access, document-level authorization before retrieval, provenance/versioning, embedding/hybrid search if justified, data retention controls, prompt injection defenses, robust entailment review, rate limits and separate held-out evaluation. No client outcomes or live LLM accuracy are claimed. This is an AI-assisted portfolio starter; personalize and validate it before presenting it as your work.
