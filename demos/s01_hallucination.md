# Demo S01 — Hallucination, grounded answers, checklist (no code)

1. In goose chat: "List 5 conclusions from the 2026 execution of my department" with no file given — plausible but invented.
2. Give it `../dados_sinteticos/execucao_2026.csv`; repeat, requiring quotations — grounded answers.
3. Show the verification checklist (`../grelhas/checklist_verificacao.md`); apply it to one answer.
4. Point: numbers come back wrong unless grounded — always against the original file.
