# Demo S01 — Hallucination, grounded answers, checklist (no code)

1. In goose chat: "List 5 conclusions from the 2026 execution of my department" with no file given — plausible but invented.
2. Give it `../synthetic_data/execution_2026.csv`; repeat, requiring quotations — grounded answers.
3. Show the verification checklist (`../rubrics/verification_checklist.md`); apply it to one answer.
4. Point: numbers come back wrong unless grounded — always against the original file.

Notebook version (D1 MNIST layers, D2 embeddings: words and movies, D3 attention on Fibonacci, D4 compounding and hallucination, D5 five steps to stop smoking (history tampering), D6 vague versus precise prompts, D7 limits: curse of dimensionality, no free lunch, lossy models, no self): `notebooks/01-foundations/` — run `make flm-up && make run-notebooks && make flm-down` (optional `SKYNET_API_KEY` for larger-model check).
